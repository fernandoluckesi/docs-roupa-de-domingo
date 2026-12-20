# Testes manuais do Mercado Pago

Roteiro para testar o pagamento da Roupa de Domingo de ponta a ponta. Cobre os dados de teste
(cartões, nomes do titular e CPF), como confirmar que o pagamento caiu e o que precisa acontecer em
cada integração depois da aprovação.

Documentos relacionados, na mesma pasta:

- [`MERCADO-PAGO.md`](./MERCADO-PAGO.md): como a integração funciona (preference, webhook e mapa de status);
- [`01-ativar-mercado-pago.md`](./01-ativar-mercado-pago.md): passo a passo para ligar o Mercado Pago e
  resolver os problemas mais comuns.

> Dados de teste conferidos na documentação do Mercado Pago em 25/11/2026. O Mercado Pago muda essas
> listas de vez em quando: antes de uma rodada grande de testes, confira a página
> [Realizar compras de teste](https://www.mercadopago.com.br/developers/pt/docs/checkout-pro/integration-test).

---

## 1. Como o pagamento funciona (resumo)

1. No checkout, o backend cria o pedido (`PENDING`) e uma *preference* no Mercado Pago (Checkout Pro).
2. O cliente é levado para a página do Mercado Pago e paga lá. **Nenhum dado de cartão passa pela loja.**
3. O Mercado Pago avisa o backend pelo webhook `POST /api/payments/webhook`.
4. O backend **não confia no aviso**: reconsulta o pagamento em `GET /v1/payments/{id}` e só então
   atualiza o pedido.
5. Se aprovado, o pedido vira `PAID` e disparam as integrações (seção 6).
6. O cliente volta para `/pagamento/sucesso`, `/pagamento/pendente` ou `/pagamento/falha`. A tela de
   sucesso consulta o pedido algumas vezes, porque o webhook pode chegar depois do cliente.

Status do pedido conforme o pagamento:

| Status no Mercado Pago                                  | Pagamento (`payments`) | Pedido (`orders`) |
| ------------------------------------------------------- | ---------------------- | ----------------- |
| `approved`                                              | `APPROVED`             | `PAID`            |
| `pending`, `in_process`, `authorized`, `in_mediation`   | `IN_PROCESS`           | `PENDING`         |
| `rejected`                                              | `REJECTED`             | `FAILED`          |
| `cancelled`                                             | `CANCELLED`            | `CANCELLED`       |
| `refunded`, `charged_back`                              | `REFUNDED`             | `REFUNDED`        |

Pedido que já está em produção, enviado ou entregue não volta para trás por causa de um aviso de
pagamento (a única exceção é o estorno, que sempre marca `REFUNDED`).

---

## 2. Onde testar

| Ambiente | Para quê | Como fica configurado |
| -------- | -------- | --------------------- |
| **A. Local, modo simulado** | Testar telas, pedido, e-mail, nota e fila de produção sem depender do Mercado Pago | `PAYMENT_DRIVER=mock` (padrão no `.env` local) |
| **B. Local com Mercado Pago de teste** | Testar o Checkout Pro de verdade, com cartões de teste e webhook | `PAYMENT_DRIVER=mercadopago`, credenciais de teste e um túnel (ngrok ou cloudflared) |
| **C. Produção (Railway)** | Conferir o fluxo publicado | Hoje responde `driver: mercadopago` em https://roupadedomingo.com.br/api/payments/config |

> **Antes de testar em produção:** confirme no Railway (variáveis do backend, sem copiar o valor para
> lugar nenhum) se o `MP_ACCESS_TOKEN` é de **teste** ou de **produção**. Com credencial de produção,
> o cartão de teste é recusado e um cartão real é **cobrado de verdade**. Com credencial de teste, o
> pedido em produção fica marcado como pago sem dinheiro de verdade: cancele esses pedidos de teste no
> backoffice depois.

### A. Local, modo simulado

1. Suba o projeto (veja `../stepByStep/COMO-RODAR.md`) com `PAYMENT_DRIVER=mock`.
2. Confira: `curl http://localhost:3333/api/payments/config` deve responder `"driver": "mock"`.
3. Faça uma compra em http://localhost:5273. Em vez do Mercado Pago, abre a tela
   `/pagamento/simulado/RD-XXXXXX`, com botões para aprovar, recusar ou deixar pendente.
4. Também dá para decidir pela API:

```bash
curl -X POST http://localhost:3333/api/payments/mock/RD-XXXXXX/approve
curl -X POST http://localhost:3333/api/payments/mock/RD-XXXXXX/reject
curl -X POST http://localhost:3333/api/payments/mock/RD-XXXXXX/pending
```

Esses endpoints só funcionam no modo simulado. Com o Mercado Pago real ligado, respondem `400`
("Simulacao indisponivel").

### B. Local com o Mercado Pago de teste

Passo a passo completo em [`01-ativar-mercado-pago.md`](./01-ativar-mercado-pago.md). Resumo:

1. Em [Suas integrações](https://www.mercadopago.com.br/developers/panel/app), abra a aplicação
   **Roupa de Domingo** e copie as **credenciais de teste** (Access Token e Public Key).
2. Na mesma aplicação, em **Dados da integração → Contas de teste**, veja a conta **Comprador** (usuário e
   senha). O Mercado Pago cria uma conta comprador e uma vendedor junto com a aplicação. Se precisar de
   outra, use **Criar conta de teste** (escolha Brasil; o país não pode ser trocado depois e contas de
   teste não podem ser apagadas).
3. Suba um túnel para o backend: `ngrok http 3333` (ou `cloudflared tunnel --url http://localhost:3333`).
4. No `.env`: `PAYMENT_DRIVER=mercadopago`, `MP_ACCESS_TOKEN` e `MP_PUBLIC_KEY` de teste,
   `MP_USE_SANDBOX=true` e `MP_NOTIFICATION_URL=https://<seu-tunel>/api/payments/webhook`.
   Opcional: `MP_WEBHOOK_SECRET` com a assinatura secreta do webhook de **teste** (seção 7).
5. Recrie o backend (`docker compose up -d --force-recreate backend` ou reinicie o `npm run start:dev`) e
   confira `GET /api/payments/config` → `"driver": "mercadopago"`.

Regras para a compra de teste não dar erro:

- Pague numa **janela anônima** e **entre com a conta de teste Comprador** quando o Mercado Pago pedir
  login. Se pedir um código por e-mail, use os 6 dígitos mostrados em **Contas de teste** no painel.
- Não pague com a sua conta real do Mercado Pago usando credenciais de teste: o Mercado Pago recusa
  pagamento entre conta real e conta de teste.
- O e-mail digitado no checkout da loja não pode ser o da conta vendedora.

---

## 3. Dados de teste

### Cartões

| Bandeira | Tipo | Número | CVV | Validade |
| -------- | ---- | ------ | --- | -------- |
| Mastercard | crédito | `5031 4332 1540 6351` | `123` | `11/30` |
| Visa | crédito | `4235 6477 2802 5682` | `123` | `11/30` |
| American Express | crédito | `3753 651535 56885` | `1234` | `11/30` |
| Elo | débito | `5067 7667 8388 8311` | `123` | `11/30` |

Algumas versões da página do Mercado Pago listam a Mastercard como `5480 8328 0103 3311`. Se uma não
for aceita, use a outra.

### Nome do titular: decide o resultado

O que define se o pagamento é aprovado ou recusado é o **nome impresso no cartão**. Use sempre o CPF
de teste **`123.456.789-09`**.

| Nome do titular | Resultado no Mercado Pago | O que a loja deve mostrar |
| --------------- | ------------------------- | ------------------------- |
| `APRO` | Aprovado | Pedido `PAID`, tela de sucesso |
| `CONT` | Pendente | Pedido `PENDING`, tela de pendente |
| `OTHE` | Recusado por erro geral | Pedido `FAILED`, tela de falha |
| `CALL` | Recusado: ligar para autorizar | `FAILED` |
| `FUND` | Recusado: saldo insuficiente | `FAILED` |
| `SECU` | Recusado: código de segurança inválido | `FAILED` |
| `EXPI` | Recusado: problema na validade | `FAILED` |
| `FORM` | Recusado: erro no formulário | `FAILED` |
| `INST` | Recusado: parcelamento inválido | `FAILED` |
| `DUPL` | Recusado: pagamento duplicado | `FAILED` |
| `LOCK` | Recusado: cartão bloqueado | `FAILED` |
| `BLAC` | Recusado: lista negra | `FAILED` |

Depois de uma recusa, o próprio Mercado Pago costuma deixar o cliente tentar de novo com outro
cartão na mesma tela. Se a segunda tentativa for `APRO`, o pedido deve terminar `PAID`.

### Pix e boleto

No ambiente de teste, Pix e boleto **ficam pendentes**: o Mercado Pago mostra o QR Code ou o boleto e
não há como "pagar" de mentira. O teste passa se o pedido ficar `PENDING`, o pagamento `IN_PROCESS` e
a loja mostrar a tela de pagamento pendente. Para ver um Pix aprovado de verdade só em produção, com
valor real (o estorno é feito pela seção 5, CT16).

---

## 4. Como confirmar que o pagamento foi feito

Confira sempre **pelo menos dois** destes pontos: a tela do cliente e o backoffice ou a API.

**4.1. Tela do cliente.** Volta em `/pagamento/sucesso?external_reference=RD-XXXXXX`. A tela consulta o
pedido 6 vezes, a cada 2,5 s. Se o webhook demorar mais que isso, ela mostra "pendente". Recarregue
depois de alguns segundos.

**4.2. API da loja (pública, sem login):**

```bash
curl https://roupadedomingo.com.br/api/payments/RD-XXXXXX/status      # produção
curl http://localhost:3333/api/payments/RD-XXXXXX/status              # local
```

Resposta esperada após aprovação: `"status": "PAID"` e `payment.status: "APPROVED"`, com `method`
(ex.: `master`, `visa`, `pix`), `installments` e `paidAt` preenchidos.

**4.3. Backoffice.** Em **Pedidos → pedido RD-XXXXXX → Valores e pagamento**: status do pagamento,
forma (com parcelas), valor, data do pagamento e o **ID do pagamento no Mercado Pago**. A linha do
tempo do pedido mostra "Pagamento approved (mercadopago)".

**4.4. Painel do Mercado Pago.**

- **Webhooks → Painel de notificações** (em Suas integrações → aplicação): cada aviso enviado, com
  status de entrega (sucesso ou falha), data e o JSON enviado. É aqui que se vê se o aviso chegou ao
  backend e dá para **reenviar** um aviso.
- **Atividade da conta vendedora de teste**: entre com a conta de teste Vendedor em
  https://www.mercadopago.com.br numa janela anônima. Pagamentos de teste aparecem ali.

**4.5. API do Mercado Pago (fonte da verdade).** Com o Access Token na variável de ambiente (nunca cole
o token em arquivo ou chat):

```bash
# pelo número do pedido (external_reference)
curl -s "https://api.mercadopago.com/v1/payments/search?external_reference=RD-XXXXXX" \
  -H "Authorization: Bearer $MP_ACCESS_TOKEN"

# pelo ID do pagamento (aparece no backoffice)
curl -s "https://api.mercadopago.com/v1/payments/123456789" \
  -H "Authorization: Bearer $MP_ACCESS_TOKEN"
```

Campos para olhar: `status`, `status_detail`, `transaction_amount` (tem que bater com o total do
pedido), `installments`, `payment_method_id` e `external_reference`.

**4.6. Banco de dados** (local: `docker exec -it rd-postgres psql -U domingo -d roupadedomingo`):

```sql
-- pedido e pagamento
select o.number, o.status, o."totalCents", p.status as pagamento, p.method, p.installments,
       p."amountCents", p."providerPaymentId", p."paidAt"
from orders o left join payments p on p."orderId" = o.id
where o.number = 'RD-XXXXXX';

-- trilha de auditoria do pagamento
select "createdAt", action, outcome, payload
from audit_logs
where "targetId" = 'RD-XXXXXX' or action like 'payment.%'
order by "createdAt" desc limit 20;
```

Eventos de auditoria esperados: `payment.status_changed`, `order.status_changed` e, com cupom,
`order.coupon_redeemed`. Em falhas: `payment.webhook.rejected` (assinatura inválida),
`payment.webhook.failed`, `payment.orphaned` (pagamento sem pedido) e `payment.amount_mismatch`
(valor divergente).

**4.7. Logs do backend.** Local: terminal do `start:dev` ou `docker compose logs -f backend`.
Produção: Railway → serviço do backend → Logs. Procure por `Preference criada para RD-XXXXXX`,
`Webhook ignorado`, `Falha ao processar webhook` e `Valor pago divergente`.

---

## 5. Roteiro de casos de teste

Para cada caso, anote o número do pedido e o resultado. "Conferir" usa os pontos da seção 4.

### Compra

| ID | Cenário | Como fazer | Resultado esperado |
| -- | ------- | ---------- | ------------------ |
| CT01 | Cartão aprovado, à vista | Titular `APRO`, 1x | Tela de sucesso; pedido `PAID`; pagamento `APPROVED`, `installments: 1`; integrações da seção 6 |
| CT02 | Cartão aprovado, parcelado | Titular `APRO`, 3x ou mais | Igual ao CT01, com o número de parcelas certo no backoffice. A loja permite até 12x |
| CT03 | Cartão recusado | Titular `OTHE` (repita com `FUND` e `SECU`) | Tela de falha; pedido `FAILED`; pagamento `REJECTED`; **nenhum** e-mail de aprovação, nota ou fila de produção |
| CT04 | Recusa e nova tentativa | `OTHE`, depois tentar de novo com `APRO` na mesma tela do Mercado Pago | Pedido termina `PAID`, com o ID do pagamento aprovado |
| CT05 | Cartão pendente | Titular `CONT` | Tela de pendente; pedido `PENDING`; pagamento `IN_PROCESS` |
| CT06 | Pix | Escolher Pix | QR Code exibido; pedido `PENDING`; tela de pendente |
| CT07 | Boleto | Escolher boleto | Boleto exibido; pedido `PENDING` |
| CT08 | Débito | Cartão Elo de débito, titular `APRO` | Pedido `PAID`, forma "débito" |
| CT09 | Com cupom | Aplicar um cupom e pagar com `APRO` | Valor cobrado no Mercado Pago = total do pedido (desconto rateado nos itens); `usedCount` do cupom sobe 1 **só** depois da aprovação |
| CT10 | Frete | Qualquer compra com frete pago | O frete aparece como item "Frete — <serviço>" na tela do Mercado Pago; total igual ao do pedido |
| CT11 | Abandono | Ir ao Mercado Pago e fechar a aba sem pagar | Pedido continua `PENDING`. A preference expira em 24 h |
| CT12 | Voltar sem pagar | Clicar em voltar para a loja na tela do Mercado Pago | Tela de pendente ou falha, sem pedido pago |
| CT13 | Cancelamento pelo cliente | Pedido `PENDING` → Minha conta → cancelar | Pedido `CANCELLED`. Pedido já pago não pode ser cancelado pelo cliente (mensagem "Só é possível cancelar pedidos que ainda não foram pagos") |

### Webhook

| ID | Cenário | Como fazer | Resultado esperado |
| -- | ------- | ---------- | ------------------ |
| CT14 | Aviso repetido | Painel de notificações → reenviar o aviso de um pedido já pago | `200`; log "ja processado"; nada é duplicado (um e-mail, uma nota, uma entrada na fila) |
| CT15 | Aviso falso, sem assinatura | `curl -X POST https://<backend>/api/payments/webhook -H 'Content-Type: application/json' -d '{"type":"payment","data":{"id":"1"}}'` | Com `MP_WEBHOOK_SECRET` configurado: `401`. Sem ele: `200` com `processed: false` (a reconsulta não acha o pagamento). Em nenhum caso um pedido é aprovado |
| CT16 | Aviso de outro tipo | Mesmo `curl` com `"type":"merchant_order"` | `200` com `processed: false` ("Webhook ignorado") |
| CT17 | Webhook fora do ar | Derrube o túnel, pague com `APRO`, suba o túnel de novo | O Mercado Pago tenta de novo a cada 15 min; ou reenvie pelo painel. O pedido termina `PAID` |

### Estorno e devolução

| ID | Cenário | Como fazer | Resultado esperado |
| -- | ------- | ---------- | ------------------ |
| CT18 | Estorno total pela loja | Pedido pago → cliente abre devolução de todos os itens → backoffice muda a devolução para **Reembolsado** | Estorno criado no Mercado Pago (`/v1/payments/{id}/refunds`); pedido e pagamento `REFUNDED`; auditoria `payment.refunded` |
| CT19 | Estorno parcial | Devolução de só parte dos itens → **Reembolsado** | Estorno parcial com o valor dos itens (descontado o cupom proporcional); pedido não vira `REFUNDED` |
| CT20 | Estorno recusado | Repetir o estorno de um pagamento já estornado | Mensagem "O Mercado Pago recusou o estorno..."; auditoria `payment.refund_failed` |
| CT21 | Estorno pelo painel do Mercado Pago | Estornar direto no painel (conta vendedora) | Chega webhook `refunded`; pedido `REFUNDED` |

### Configuração

| ID | Cenário | Como fazer | Resultado esperado |
| -- | ------- | ---------- | ------------------ |
| CT22 | Driver ativo | `GET /api/payments/config` | `mercadopago` com credenciais; `mock` sem elas |
| CT23 | Simulação bloqueada | Com Mercado Pago ligado, `POST /api/payments/mock/RD-XXXXXX/approve` | `400` "Simulacao indisponivel" |
| CT24 | Credencial inválida | Token errado no `.env` local | Checkout mostra "Nao foi possivel iniciar o pagamento no Mercado Pago"; log com o erro da API |

---

## 6. Integrações disparadas pela aprovação

Quando o pagamento é aprovado (e o valor bate com o pedido), o backend faz, nesta ordem:

| Integração | O que conferir |
| ---------- | -------------- |
| Pedido `PAID` e linha do tempo | Backoffice → pedido; "Pagamento approved (mercadopago)" na linha do tempo |
| Cupom | `usedCount` do cupom +1 (`select code, "usedCount" from coupons`) |
| E-mail "pagamento aprovado" | Com `MAIL_DRIVER=log` (padrão local) aparece só no log, com o destinatário mascarado. Com `MAIL_DRIVER=smtp` chega na caixa do cliente |
| Nota fiscal | Registro em `invoices`. No driver atual (mock) a nota **não tem validade fiscal**: log "Nota ... registrada ... (driver mock, sem validade fiscal)" |
| Fila de produção | Pedido aparece na fila do backoffice (tabela `fulfillments`, status `QUEUED`) |
| Analytics | Evento de compra (Google Analytics / Meta) disparado pela tela de sucesso, só quando o pedido já está pago |

Uma falha na nota ou na fila de produção **não** desfaz a aprovação: vai para o log e o pedido
continua `PAID`.

**Ponto de atenção (comportamento atual):** cancelar o pedido não cancela a cobrança no Mercado Pago.
Se o cliente pagar depois de cancelar (por exemplo, um Pix ou boleto gerado antes do cancelamento), o
aviso de aprovação muda o pedido de `CANCELLED` para `PAID` e ele entra na fila de produção. Para
testar: gere um Pix em produção, cancele o pedido na loja e pague o Pix. Se a regra desejada for outra
(manter cancelado e estornar automaticamente), é preciso mudar o backend.

Trava de segurança: se o valor aprovado diferir do total do pedido em mais de 1 centavo, o pagamento
é salvo, mas o pedido **não** é liberado. Fica registrado `payment.amount_mismatch` e uma nota na linha
do tempo ("em análise manual"). Não dá para provocar isso pelo checkout; só aparece se alguém mexer no
valor do pedido depois de criar a preference.

---

## 7. Assinatura do webhook (`MP_WEBHOOK_SECRET`)

- No painel: Suas integrações → aplicação → **Webhooks → Configurar notificações**. Há uma URL para o
  **modo teste** e outra para **produção**, cada uma com a sua assinatura secreta. Evento: **Pagamentos**.
- URL configurada hoje (modo teste):
  `https://frontend-roupa-de-domingo-production.up.railway.app/api/payments/webhook`. Para o domínio
  definitivo, use `https://roupadedomingo.com.br/api/payments/webhook` (o nginx do frontend repassa
  `/api` ao backend).
- A assinatura secreta vai em `MP_WEBHOOK_SECRET` no backend. Com ela, aviso sem o header `x-signature`
  válido recebe `401`. Use a assinatura do **mesmo modo** (teste ou produção) das credenciais, senão
  todo aviso verdadeiro também é rejeitado.
- O Mercado Pago espera resposta `200`/`201` em até 22 s. O backend responde `200` mesmo quando não
  consegue processar (para não entrar em reenvio infinito). O motivo fica no log e na auditoria.

---

## 8. Checklist antes de cobrar de verdade

- [ ] CT01 a CT13 passaram no ambiente B (local com Mercado Pago de teste).
- [ ] CT14 a CT17 passaram, com `MP_WEBHOOK_SECRET` de teste configurado.
- [ ] CT18 e CT19 passaram (estorno total e parcial).
- [ ] Aplicação homologada no Mercado Pago e credenciais de **produção** (`APP_USR-...`) no Railway, com
      `MP_USE_SANDBOX=false`.
- [ ] Webhook de **produção** cadastrado com a URL do domínio definitivo e a assinatura de produção
      em `MP_WEBHOOK_SECRET`.
- [ ] `FRONTEND_URL` com o domínio público (monta as URLs de volta do Mercado Pago).
- [ ] Uma compra real de valor baixo com Pix: aprovou, entrou na fila e o e-mail chegou. Depois,
      estorne pelo backoffice (CT18) e confira o dinheiro de volta.
- [ ] Pedidos de teste cancelados no backoffice.
