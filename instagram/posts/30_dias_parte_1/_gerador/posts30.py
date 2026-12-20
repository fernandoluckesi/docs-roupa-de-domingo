# -*- coding: utf-8 -*-
"""Roteiro de 30 dias (20/12/2026 a 18/01/2027) - Roupa de Domingo.

Cada post = uma pasta dia-XX_AAAA-MM-DD_slug com os PNGs (1080x1350) e legenda.txt.
Tipos de slide:
  F(img, tag, preco)        foto do produto ocupando quase todo o quadro
  A(categoria, key, tom)    a arte de impressão original, em tela cheia (tom: escura|clara)
  CTA(titulo, imgs, sub)    fechamento do carrossel com preço e chamada
  CAPA(titulo, imgs, sub)   capa de carrossel temático (guia, kit...)
"""

CAM, OVS, MGC, CAN = ("Camiseta", "Camiseta oversized", "Moletom gola careca", "Caneca")
PR = {CAM: "R$ 99,90", OVS: "R$ 99,90", MGC: "R$ 134,90", CAN: "R$ 64,90"}
# Posts sem preço (preço muda e o anúncio fica velho): True volta a mostrar a etiqueta "A PARTIR DE"
MOSTRAR_PRECO = False


def F(img, tag, preco=None, zoom=None, fy=None):
    return dict(t="foto", img=img + ".jpg", tag=tag, preco=(preco or PR.get(tag)) if MOSTRAR_PRECO else None, zoom=zoom, fy=fy)


def D(key, tag="Camiseta", preco=None, label=None):
    """Foto realista da camiseta dobrada (render 3D com a arte original)."""
    return dict(t="dobrada", img=key + ".png", tag=tag, preco=(preco or PR[CAM]) if MOSTRAR_PRECO else None, label=label)


def A(cat, key, tom="escura"):
    return dict(t="arte", cat=cat, key=key, tom=tom)


def CTA(titulo, imgs, sub="Tem mais frase no site. Link na bio."):
    return dict(t="cta", titulo=titulo, imgs=[i + ".jpg" for i in imgs], sub=sub)


def CAPA(titulo, imgs, sub=""):
    return dict(t="capa", titulo=titulo, imgs=[i + ".jpg" for i in imgs], sub=sub)


TAGS = "#roupadedomingo #camisetaengracada #humoracido #camisetacomfrase"

POSTS = [
# ------------------------------------------------------------------ 01
dict(dia=1, data="2026-12-20", slug="mais-inutil-que-feriado-no-domingo", formato="Carrossel",
     chip="HOJE É DOMINGO",
     produto="Mais inútil que feriado no domingo (camiseta, oversized, caneca)",
     slides=[D("mais-inutil-que-feriado-no-domingo"),
             F("camiseta-mais-inutil-que-feriado-no-domingo-m-preta", CAM),
             A("camisetas-e-oversized", "mais-inutil-que-feriado-no-domingo", "escura"),
             F("oversized-mais-inutil-que-feriado-no-domingo", OVS),
             F("caneca-mais-inutil-que-feriado-no-domingo-branca", CAN),
             CTA("Inútil, sim.<br><em>Mas bem vestido.</em>", ["camiseta-mais-inutil-que-feriado-no-domingo-f-branca", "caneca-mais-inutil-que-feriado-no-domingo-preta"])],
     legenda="""Existe coisa mais triste que feriado que cai no domingo? 📅

Existe: aquele colega que só aparece na reunião pra dizer "concordo com o que foi dito".

Mais inútil que feriado no domingo. Serve pra:
• O cunhado que "ajuda" na mudança segurando a porta
• O botão de fechar a porta do elevador
• Você, hoje, das 9h às 22h (e com todo o direito)

👉 Arrasta: camiseta, oversized e caneca.

Marca aquela pessoa. Ela nem vai se dar ao trabalho de responder. 👇

🛒 Link na bio.

#domingo #feriado #preguica """ + TAGS),
# ------------------------------------------------------------------ 02
dict(dia=2, data="2026-12-21", slug="dieta-vai-e-dieta-vem", formato="Carrossel",
     chip="SEGUNDA-FEIRA, DIA DE DIETA",
     produto="Camiseta Dieta vai e dieta vem (feminina e masculina)",
     slides=[D("dieta-vai-e-dieta-vem"),
             F("camiseta-dieta-vai-e-dieta-vem-f-branca", CAM),
             A("camisetas-e-oversized", "dieta-vai-e-dieta-vem", "clara"),
             F("camiseta-dieta-vai-e-dieta-vem-m-preta", CAM),
             CTA("A dieta começa<br><em>segunda. A outra.</em>", ["camiseta-dieta-vai-e-dieta-vem-f-preta", "camiseta-dieta-vai-e-dieta-vem-m-branca"])],
     legenda="""Cronograma oficial da dieta: 🥗

08h: salada de fruta
12h: salada de verdade
15h: "só um cafezinho"
15h04: pastel de Belém

Dieta vai e dieta vem. Já comi salada, mas prefiro um pastelzinho de Belém.

Hoje é segunda, dia mundial de começar a dieta. Terça é o dia mundial de explicar por que não deu.

👉 Arrasta: tem versão feminina, masculina, preta e branca. Aqui pode repetir.

Marca quem começa a dieta toda segunda (desde 2019). 👇

🛒 Link na bio.

#dieta #segundafeira #comida #pasteldebelem """ + TAGS),
# ------------------------------------------------------------------ 03
dict(dia=3, data="2026-12-22", slug="bem-no-ano-do-meu-aniversario", formato="Foto única",
     chip="RETROSPECTIVA 2026",
     produto="Caneca Bem no ano do meu aniversário (branca)",
     slides=[F("caneca-bem-no-ano-do-meu-aniversario-branca", CAN)],
     legenda="""Resumo de 2026 em uma frase: bem no ano do meu aniversário. 🎂

O chuveiro queimou. O celular caiu na privada. O aluguel subiu. O crush casou.

E tudo isso, coincidentemente, bem no ano do seu aniversário. Que azar, né? Pena que acontece todo ano.

A caneca pra tomar café enquanto você faz a lista do que mais deu errado. ☕

Marca o amigo que tem história ruim pra contar todo ano (bem no ano do aniversário dele). 👇

🛒 Link na bio.

#aniversario #retrospectiva2026 #caneca """ + TAGS),
# ------------------------------------------------------------------ 04
dict(dia=4, data="2026-12-23", slug="te-ouvi-so-nao-escutei", formato="Carrossel",
     chip="ÁUDIO DE 4 MINUTOS",
     produto="Te ouvi. Só não escutei (camiseta, caneca)",
     slides=[D("te-ouvi-so-nao-escutei"),
             F("camiseta-te-ouvi-so-nao-escutei-m-preta", CAM),
             A("camisetas-e-oversized", "te-ouvi-so-nao-escutei", "escura"),
             F("caneca-te-ouvi-so-nao-escutei-branca", CAN),
             CTA("Ouvido seletivo.<br><em>Agora em algodão.</em>", ["camiseta-te-ouvi-so-nao-escutei-f-preta", "caneca-te-ouvi-so-nao-escutei-preta"])],
     legenda="""Você recebeu um áudio de 4 minutos e 37 segundos. 🎧

Começa com "então..." e tem 40 segundos de vento.

Você: ouviu em 2x, lavou a louça, pensou na vida, respondeu "kkkk verdade".

Te ouvi. Só não escutei. 🙂

Vale também pra reunião que podia ser e-mail, pra história que você já ouviu 6 vezes e pro "a gente precisa conversar".

👉 Arrasta: camiseta e caneca.

Manda pra quem só se comunica por podcast. Sem legenda, a pessoa vai entender. 👇

🛒 Link na bio.

#audiodewhatsapp #whatsapp #sarcasmo """ + TAGS),
# ------------------------------------------------------------------ 05
dict(dia=5, data="2026-12-24", slug="socialmente-indisponivel", formato="Carrossel",
     chip="STATUS: OFFLINE",
     produto="Moletom gola careca Socialmente indisponível (cinza, preto e branco)",
     slides=[F("moletom-gola-careca-socialmente-indisponivel-m-cinza", MGC),
             A("moletons", "socialmente-indisponivel", "clara"),
             F("moletom-gola-careca-socialmente-indisponivel-m-preta", MGC),
             F("moletom-gola-careca-socialmente-indisponivel-m-branca", MGC),
             CTA("Visto por último:<br><em>não interessa.</em>", ["moletom-gola-careca-socialmente-indisponivel-m-preta", "moletom-gola-careca-socialmente-indisponivel-m-cinza"])],
     legenda="""Carimbado, protocolado e sem previsão de retorno. 🔴

Socialmente indisponível.

Não é grosseria, é comunicação clara:
"Bora marcar?" → Indisponível.
"Vai ter só gente legal" → Indisponível.
"Passa aqui rapidinho" → Duplamente indisponível.

O moletom faz o trabalho de dizer não, e você nem precisa inventar dor de cabeça.

👉 Arrasta: cinza, preto e branco. O carimbo é o mesmo em todos.

Marca o amigo que confirma presença e some. Ele não vai responder, mas marca. 👇

🛒 Link na bio.

#introvertido #antissocial #moletom #ficaemcasa """ + TAGS),
# ------------------------------------------------------------------ 06
dict(dia=6, data="2026-12-25", slug="se-eu-gostasse-de-mimimi", formato="Carrossel",
     chip="ZONA LIVRE DE MIMIMI",
     produto="Se eu gostasse de mimimi eu comprava um gato gago (camiseta, oversized, caneca)",
     slides=[D("se-eu-gostasse-de-mimimi"),
             F("camiseta-se-eu-gostasse-de-mimimi-m-preta", CAM),
             A("camisetas-e-oversized", "se-eu-gostasse-de-mimimi", "escura"),
             F("oversized-se-eu-gostasse-de-mimimi", OVS),
             F("caneca-se-eu-gostasse-de-mimimi-branca", CAN),
             CTA("Reclamação?<br><em>Fale com o gato.</em>", ["camiseta-se-eu-gostasse-de-mimimi-f-branca", "caneca-se-eu-gostasse-de-mimimi-preta"])],
     legenda="""Se eu gostasse de mimimi, eu comprava um gato gago. 🐱

Mi... mi... miau.

Para usar quando alguém:
• Reclamar do ar-condicionado (dos dois lados)
• Mandar "nada não, deixa" e esperar você insistir
• Escrever "ok." com ponto final

Nosso site tem até um gato gago na entrada. Vai lá conferir se você passa no teste.

👉 Arrasta: camiseta, oversized e caneca.

Marca o dono do mimimi. Se ele reclamar da marcação, está confirmado. 👇

🛒 Link na bio.

#mimimi #gato #sarcasmo """ + TAGS),
# ------------------------------------------------------------------ 07
dict(dia=7, data="2026-12-26", slug="mais-perdido-que-azeitona-na-boca-de-banguelo", formato="Carrossel",
     chip="SÁBADO SEM GPS",
     produto="Mais perdido que azeitona na boca de banguelo (camiseta, oversized, caneca)",
     slides=[D("mais-perdido-que-azeitona-na-boca-de-banguelo"),
             F("camiseta-mais-perdido-que-azeitona-na-boca-de-banguelo-m-preta", CAM),
             A("camisetas-e-oversized", "mais-perdido-que-azeitona-na-boca-de-banguelo", "escura"),
             F("oversized-mais-perdido-que-azeitona-na-boca-de-banguelo", OVS),
             F("caneca-mais-perdido-que-azeitona-na-boca-de-banguelo-branca", CAN),
             CTA("Perdido, sim.<br><em>Com estilo.</em>", ["camiseta-mais-perdido-que-azeitona-na-boca-de-banguelo-f-branca", "caneca-mais-perdido-que-azeitona-na-boca-de-banguelo-preta"])],
     legenda="""Recalculando a rota. 📍

Mais perdido que azeitona na boca de banguelo: roda, roda, roda e não chega a lugar nenhum.

Você vai se identificar se já:
• Entrou num cômodo e esqueceu o motivo
• Acenou pra quem não estava acenando pra você
• Disse "deixa comigo" sem ter entendido nada

👉 Arrasta: camiseta, oversized e caneca. Dessa vez o caminho é só pro lado.

Marca o amigo que se perde até com o GPS ligado. 👇

🛒 Link na bio.

#perdido #sabado #memes """ + TAGS),
# ------------------------------------------------------------------ 08
dict(dia=8, data="2026-12-27", slug="hoje-eu-so-existo-ultima-semana-do-ano", formato="Carrossel",
     chip="O LIMBO DO FIM DE DEZEMBRO",
     produto="Hoje eu só existo (oversized, moletom gola careca, camiseta)",
     slides=[D("hoje-eu-so-existo"),
             F("oversized-hoje-eu-so-existo", OVS),
             A("camisetas-e-oversized", "hoje-eu-so-existo", "clara"),
             F("moletom-gola-careca-hoje-eu-so-existo-m-preta", MGC),
             F("camiseta-hoje-eu-so-existo-f-branca", CAM),
             CTA("Que dia é hoje?<br><em>Ninguém sabe.</em>", ["oversized-hoje-eu-so-existo", "moletom-gola-careca-hoje-eu-so-existo-m-preta"])],
     legenda="""Bem-vindo ao limbo da última semana do ano. 🫠

Que dia é hoje? Ninguém sabe.
Tem que trabalhar? Talvez.
Já é 2027? Quase.
O que você vai fazer? Existir (e olhe lá).

A semana mais confusa do ano merece a frase mais honesta da loja.

👉 Arrasta: oversized, moletom gola careca e camiseta. Escolhe a que dá menos trabalho de vestir.

Comenta "EXISTO" se você também não sabe que dia é hoje. 👇

🛒 Link na bio.

#ultimasemanadoano #ferias #preguica #mood """ + TAGS),
# ------------------------------------------------------------------ 09
dict(dia=9, data="2026-12-28", slug="diferenca-de-um-soco-e-um-aluno-de-federal", formato="Foto única",
     chip="HUMOR POLÍTICO (CUIDADO, PEGA)",
     produto="Camiseta Qual a diferença de um soco e um aluno de federal? (preta)",
     slides=[F("camiseta-diferenca-de-um-soco-e-um-aluno-de-federal-m-preta", CAM)],
     legenda="""Qual a diferença de um soco e um aluno de uma Federal? 🥊📚

O soco pode ser de direita.

Calma. Respira. É só uma piada. Se você riu, ótimo. Se ficou bravo, melhor ainda: comenta aí que o algoritmo agradece.

Pra usar no churrasco de fim de ano e descobrir rapidinho quem da família não tem senso de humor.

⚠️ Humor político. A gente debocha de todo mundo, igualmente.

🛒 Link na bio.

#humorpolitico #federal #universidade #piada """ + TAGS),
# ------------------------------------------------------------------ 10
dict(dia=10, data="2026-12-29", slug="nunca-uma-melhoria-retrospectiva", formato="Carrossel",
     chip="RETROSPECTIVA 2026",
     produto="Nunca uma melhoria. Sempre uma piora (camiseta, caneca)",
     slides=[D("nunca-uma-melhoria"),
             F("camiseta-nunca-uma-melhoria-m-preta", CAM),
             A("camisetas-e-oversized", "nunca-uma-melhoria", "escura"),
             F("caneca-nunca-uma-melhoria-branca", CAN),
             CTA("2026 em uma frase.<br><em>De nada.</em>", ["camiseta-nunca-uma-melhoria-f-branca", "caneca-nunca-uma-melhoria-branca"])],
     legenda="""Retrospectiva 2026, versão sincera: 📉

Janeiro: "esse ano vai!"
Abril: "calma, ainda dá"
Agosto: "pelo menos tenho saúde"
Dezembro: nunca uma melhoria. Sempre uma piora.

A gente fez a camiseta e a caneca. Porque se é pra piorar, que seja pelo menos com café. ☕

👉 Arrasta e escolhe o seu formato de resumo do ano.

Comenta com um emoji como foi o seu 2026. A gente começa: 🫠

🛒 Link na bio.

#retrospectiva2026 #fimdeano #2026 #sarcasmo """ + TAGS),
# ------------------------------------------------------------------ 11
dict(dia=11, data="2026-12-30", slug="kkkkkkkkk-chorei", formato="Foto única",
     chip="REAÇÃO OFICIAL A 2026",
     produto="Camiseta KKKKKKKKK KKKKKKKKK (chorei) (branca)",
     slides=[F("camiseta-kkkkkkkkk-chorei-m-branca", CAM, "R$ 89,90")],
     legenda="""Quando alguém pergunta como foi o seu ano:

KKKKKKKKK KKKKKKKKK (chorei) 😂😭

Não dá pra saber se é riso ou choro. Igual o seu extrato bancário de dezembro.

A camiseta que responde por você em qualquer situação: piada ruim, boleto, resultado do jogo, e-mail do chefe às 23h.

Comenta só "KKKKKK" se você entendeu tudo. 👇

🛒 Link na bio.

#kkkk #meme #fimdeano #rir """ + TAGS),
# ------------------------------------------------------------------ 12
dict(dia=12, data="2026-12-31", slug="metas-para-2027-evite-acidentes", formato="Carrossel",
     chip="RÉVEILLON: METAS PARA 2027",
     produto="Evite acidentes. Faça de propósito (camiseta, oversized, caneca)",
     slides=[D("evite-acidentes-faca-de-proposito"),
             F("camiseta-evite-acidentes-faca-de-proposito-m-branca", CAM),
             A("camisetas-e-oversized", "evite-acidentes-faca-de-proposito", "clara"),
             F("oversized-evite-acidentes-faca-de-proposito", OVS),
             F("caneca-evite-acidentes-faca-de-proposito-branca", CAN),
             CTA("Meta 2027:<br><em>errar de propósito.</em>", ["camiseta-evite-acidentes-faca-de-proposito-m-preta", "caneca-evite-acidentes-faca-de-proposito-preta"])],
     legenda="""Metas para 2027: 🥂

❌ Parar de fazer besteira
✅ Fazer besteira, mas de propósito

Evite acidentes. Faça de propósito. Assim, quando der errado, pelo menos foi planejado.

A gente deseja pra você um 2027 cheio de decisões ruins tomadas com muita convicção. 🎆

👉 Arrasta: camiseta branca (combina com o réveillon), oversized e caneca.

Comenta a pior decisão que você vai tomar em 2027. A nossa foi postar isso. 👇

Feliz Ano Novo da Roupa de Domingo! 🍾

🛒 Link na bio.

#reveillon #anonovo #2027 #metas """ + TAGS),
# ------------------------------------------------------------------ 13
dict(dia=13, data="2027-01-01", slug="acordei-disposto-1-de-janeiro", formato="Carrossel",
     chip="1º DE JANEIRO, 14H",
     produto="Moletom gola careca Acordei disposto (cinza e preto)",
     slides=[F("moletom-gola-careca-acordei-disposto-m-cinza", MGC),
             A("moletons", "acordei-disposto", "clara"),
             F("moletom-gola-careca-acordei-disposto-m-preta", MGC),
             CTA("Meta do dia:<br><em>voltar a dormir.</em>", ["moletom-gola-careca-acordei-disposto-m-cinza", "moletom-gola-careca-acordei-disposto-m-preta"])],
     legenda="""Feliz 2027! ✨

Acordei disposto.

A voltar a dormir. 😴

Primeiro dia do ano e a gente já está cumprindo todas as metas: hidratar (água de coco), descansar (muito) e não responder ninguém (ainda).

O moletom oficial de 1º de janeiro, das 14h em diante.

👉 Arrasta sem pressa: cinza, preto e a arte de perto.

Comenta 😴 se você ainda está na cama lendo isso.

🛒 Link na bio (quando você levantar, sem pressa).

#anonovo #2027 #primeirodoano #preguica """ + TAGS),
# ------------------------------------------------------------------ 14
dict(dia=14, data="2027-01-02", slug="e-de-cair-o-cu-da-bunda", formato="Foto única",
     chip="HUMOR ÁCIDO: FATURA DE JANEIRO",
     produto="Camiseta É de cair o cu da bunda (preta)",
     slides=[F("camiseta-e-de-cair-o-cu-da-bunda-m-preta", CAM)],
     legenda="""A fatura do cartão de dezembro chegando em janeiro: 💳

É de cair o cu da bunda.

IPVA, IPTU, material escolar, as compras que você "parcelou sem pensar" e aquele Uber das 4 da manhã no réveillon.

Pelo menos agora você tem uma camiseta que expressa exatamente o seu sentimento sobre a vida financeira.

Marca quem vai precisar de um abraço quando abrir o app do banco. 👇

🛒 Link na bio (sim, a gente sabe a ironia).

#janeiro #fatura #boletos #vidaadulta """ + TAGS),
# ------------------------------------------------------------------ 15
dict(dia=15, data="2027-01-03", slug="nao-sou-airton-senna", formato="Foto única",
     chip="CANTADA DE VERÃO",
     produto="Camiseta Gata, não sou Airton Senna mas quero me acabar nas suas curvas (preta)",
     slides=[F("camiseta-nao-sou-airton-senna-m-preta", CAM)],
     legenda="""Temporada de verão aberta. 🏖️

Gata, não sou Airton Senna, mas quero me acabar nas suas curvas. 🏎️

A cantada mais ruim do Brasil, agora com garantia de 0% de eficácia comprovada.

Use na praia por sua conta e risco. Se funcionar, conta pra gente nos comentários porque nós também estamos chocados.

Marca aquele amigo que acha que essa cantada funciona. 👇

🛒 Link na bio.

#verao #praia #cantada #cantadaruim """ + TAGS),
# ------------------------------------------------------------------ 16
dict(dia=16, data="2027-01-04", slug="na-minha-maquina-funciona-volta-ao-trabalho", formato="Carrossel",
     chip="VOLTA AO TRABALHO (INFELIZMENTE)",
     produto="Na minha máquina funciona (camiseta dobrada, oversized, camiseta) + caneca Te ouvi pra daily",
     slides=[D("na-minha-maquina-funciona"),
             F("oversized-na-minha-maquina-funciona", OVS),
             A("camisetas-e-oversized", "na-minha-maquina-funciona", "clara"),
             F("caneca-te-ouvi-so-nao-escutei-branca", CAN) | dict(label="E PRA DAILY DE SEGUNDA"),
             F("camiseta-na-minha-maquina-funciona-m-branca", CAM),
             CTA("Primeiro deploy do ano?<br><em>Sem testes.</em>", ["oversized-na-minha-maquina-funciona", "caneca-te-ouvi-so-nao-escutei-branca"])],
     legenda="""Primeira segunda-feira de 2027. 💻

Você: abre o notebook depois de 15 dias.
O notebook: 47 atualizações pendentes.
O sistema: fora do ar.
Você: "na minha máquina funciona".

A desculpa oficial da TI brasileira, em camiseta e oversized. E de bônus a caneca Te ouvi. Só não escutei, pra primeira daily do ano.

👉 Arrasta e escolhe a sua versão de "não fui eu".

Marca o dev que fez deploy no dia 23/12 e sumiu. Ele sabe. 👇

🛒 Link na bio.

#programador #dev #devhumor #voltaaotrabalho """ + TAGS),
# ------------------------------------------------------------------ 17
dict(dia=17, data="2027-01-05", slug="piadas-politicas-as-vezes-elas-sao-eleitas", formato="Carrossel",
     chip="HUMOR POLÍTICO: LANÇAMENTO",
     produto="O problema das piadas políticas é que às vezes elas são eleitas (camiseta, moletom, caneca)",
     slides=[D("piadas-politicas"),
             F("camiseta-piadas-politicas-m-preta", CAM),
             A("camisetas-e-oversized", "piadas-politicas", "escura"),
             F("moletom-gola-careca-piadas-politicas-m-cinza", MGC),
             F("caneca-piadas-politicas-branca", CAN),
             CTA("A piada acaba.<br><em>O mandato não.</em>", ["camiseta-piadas-politicas-f-branca", "caneca-piadas-politicas-preta"])],
     legenda="""Estampa nova na loja. 🗳️

O problema das piadas políticas é que às vezes elas são eleitas.

E aí a piada dura 4 anos, com direito a verba de gabinete.

De qual político a gente está falando? Do seu. Do outro também. A carapuça é tamanho único e serve em todos os partidos.

👉 Arrasta: camiseta, moletom e caneca. Voto em três opções, e todas cumprem o que prometem.

Comenta 🗳️ se você pensou em alguém. Sem citar nome, que o jurídico aqui é de domingo. 👇

🛒 Link na bio.

#humorpolitico #politica #piada #lancamento """ + TAGS),
# ------------------------------------------------------------------ 18
dict(dia=18, data="2027-01-06", slug="tao-feio-tao-feia-casal", formato="Carrossel",
     chip="HUMOR ÁCIDO: KIT CASAL",
     produto="Tão feio que a lágrima sai pelo ouvido + Tão feio que faz pipoca",
     slides=[F("camiseta-tao-feio-que-a-lagrima-sai-pelo-ouvido-m-preta", CAM) | dict(label="ELE"),
             F("camiseta-tao-feia-que-faz-pipoca-f-preta", CAM) | dict(label="ELA"),
             A("camisetas-e-oversized", "tao-feio-que-a-lagrima-sai-pelo-ouvido", "escura"),
             A("camisetas-e-oversized", "tao-feia-que-faz-pipoca", "escura"),
             CTA("O casal mais bonito<br><em>(mentira).</em>", ["camiseta-tao-feio-que-a-lagrima-sai-pelo-ouvido-m-preta", "camiseta-tao-feia-que-faz-pipoca-f-preta"])],
     legenda="""Kit casal pra quem já superou a fase de elogios. 💑

Ele: tão feio que a lágrima sai pelo ouvido pra não passar pelo rosto. 😢
Ela: tão feio que faz pipoca assustando o milho. 🍿

Amor de verdade é isso: rir da cara um do outro (literalmente) e continuar junto.

👉 Arrasta e veja as artes de perto.

Marca o seu mozão e vê se ele(a) ainda fala com você amanhã. 👇

⚠️ Humor ácido. Não nos responsabilizamos por términos.

🛒 Link na bio.

#casal #humordecasal #humoracido #namorados #roupadedomingo #camisetaengracada #camisetacomfrase"""),
# ------------------------------------------------------------------ 19
dict(dia=19, data="2027-01-07", slug="lugar-de-mulher-e-onde-ela-quiser", formato="Foto única",
     chip="LACREI (OFICIALMENTE)",
     produto="Camiseta Lugar de mulher é... onde ela quiser (lacrei) (feminina, branca)",
     slides=[F("camiseta-lugar-de-mulher-e-onde-ela-quiser-f-branca", CAM)],
     legenda="""Lugar de mulher é... 👀

Onde ela quiser. (Lacrei.) 💅

Na cozinha? Se ela quiser.
Na diretoria? Se ela quiser.
No sofá às 15h de uma quinta sem dar satisfação? Principalmente se ela quiser.

A camiseta que começa como piada e termina dando aula. Igual a sua amiga no grupo da família.

Marca a mulher que está onde ela quer (e não aceita opinião). 👇

🛒 Link na bio.

#lugardemulher #mulheres #lacrei """ + TAGS),
# ------------------------------------------------------------------ 20
dict(dia=20, data="2027-01-08", slug="voce-nao-devia-estar-aqui", formato="Foto única",
     chip="AVISO IMPORTANTE",
     produto="Camiseta Você não devia estar aqui (preta)",
     slides=[F("camiseta-voce-nao-devia-estar-aqui-m-preta", CAM, "R$ 119,90")],
     legenda="""Você não devia estar aqui. 👁️

Nem nesse post, nem nessa festa, nem nesse emprego, nem nesse relacionamento. Mas já que está, aproveita e veste a camiseta.

Funciona em qualquer lugar: no rolê que você foi por educação, na reunião que você foi adicionado por engano, no grupo da família que ninguém pediu pra entrar.

Comenta onde você não devia estar agora. A gente começa: no trabalho, rolando o Instagram. 👇

🛒 Link na bio.

#sextafeira #sexta #mood """ + TAGS),
# ------------------------------------------------------------------ 21
dict(dia=21, data="2027-01-09", slug="teu-cu-a-resposta-universal", formato="Carrossel",
     chip="HUMOR ÁCIDO: A RESPOSTA UNIVERSAL",
     produto="Teu cu (camiseta, oversized, caneca)",
     slides=[D("teu-cu"),
             F("camiseta-teu-cu-m-preta", CAM),
             A("camisetas-e-oversized", "teu-cu", "escura"),
             F("oversized-teu-cu", OVS),
             F("caneca-teu-cu-branca", CAN),
             CTA("Duas palavras.<br><em>Resolve tudo.</em>", ["camiseta-teu-cu-m-branca", "caneca-teu-cu-preta"])],
     legenda="""Pergunta: qualquer uma.
Resposta: 👉 Teu cu.

"Vai fazer o que no fim de semana?"
"Já fez a planilha?"
"Quem comeu meu iogurte da geladeira?"

Duas palavras. Zero explicação. Funciona desde a 5ª série e nunca saiu de moda.

👉 Arrasta: camiseta, oversized e caneca. Escolhe o formato da sua resposta.

⚠️ Contém palavrão. Não use na entrevista de emprego (ou use, a gente não manda em você).

Marca quem vai responder isso nos comentários. 👇

🛒 Link na bio.

#teucu #humoracido #resposta #quintasérie #roupadedomingo #camisetaengracada #camisetacomfrase"""),
# ------------------------------------------------------------------ 22
dict(dia=22, data="2027-01-10", slug="desenhista-da-bandeira-do-japao", formato="Carrossel",
     chip="DOMINGO, MODO ECONOMIA",
     produto="Desenhista da bandeira do Japão (moletom, camiseta, caneca)",
     slides=[F("moletom-gola-careca-desenhista-da-bandeira-do-japao-m-preta", MGC),
             A("moletons", "desenhista-da-bandeira-do-japao", "escura"),
             F("camiseta-desenhista-da-bandeira-do-japao-m-branca", CAM),
             F("caneca-desenhista-da-bandeira-do-japao-branca", CAN),
             CTA("Esforço mínimo.<br><em>Estilo máximo.</em>", ["moletom-gola-careca-desenhista-da-bandeira-do-japao-m-preta", "caneca-desenhista-da-bandeira-do-japao-branca"])],
     legenda="""Uma bolinha vermelha. Fundo branco. Pronto, entregou. 🇯🇵

O desenhista da bandeira do Japão é o nosso santo padroeiro do domingo: fez o mínimo, virou símbolo nacional e nunca precisou explicar nada pra ninguém.

Hoje a gente honra a memória dele não fazendo absolutamente nada. Com estampa, pra ficar oficial.

👉 Arrasta pro lado: moletom, camiseta e caneca. Escolher já é esforço demais, a gente sabe.

Marca aquele amigo que ainda não respondeu o grupo desde sexta. 👇

🛒 Link na bio.

#domingo #preguica #mood """ + TAGS),
# ------------------------------------------------------------------ 23
dict(dia=23, data="2027-01-11", slug="se-nao-puder-ajudar-atrapalhe", formato="Carrossel",
     chip="SEGUNDA-FEIRA COLABORATIVA",
     produto="Se não puder ajudar, atrapalhe (camiseta, caneca)",
     slides=[F("camiseta-se-nao-puder-ajudar-atrapalhe-m-preta", CAM),
             A("camisetas-e-oversized", "se-nao-puder-ajudar-atrapalhe", "escura"),
             F("caneca-se-nao-puder-ajudar-atrapalhe-branca", CAN),
             CTA("Trabalho em equipe.<br><em>Do seu jeito.</em>", ["camiseta-se-nao-puder-ajudar-atrapalhe-m-branca", "caneca-se-nao-puder-ajudar-atrapalhe-preta"])],
     legenda="""Trabalho em equipe é isso aí. 🤝

Se não puder ajudar, atrapalhe. O importante é participar.

Perfeita para:
• Reunião de alinhamento sobre o alinhamento
• Aquele "só uma sugestão" às 18h de sexta
• Grupo da família organizando o churrasco de domingo

👉 Arrasta: camiseta e caneca, com a arte de perto.

Marca o colega que responde "tô vendo aqui" e some por 3 dias. 👇

🛒 Link na bio.

#segundafeira #trabalho #reuniao """ + TAGS),
# ------------------------------------------------------------------ 24
dict(dia=24, data="2027-01-12", slug="aceita-que-doi-menos-casais", formato="Foto única",
     chip="PARA CASAIS (HONESTOS)",
     produto="Caneca Aceita que dói menos (dói igual) (branca)",
     slides=[F("caneca-aceita-que-doi-menos-branca", CAN, "R$ 69,90")],
     legenda="""Toda discussão de casal termina do mesmo jeito: ☕

"Tá bom, você tem razão."
(Não tem.)

Aceita que dói menos. Dói igual, mas pelo menos acaba antes do jantar esfriar.

A caneca oficial de quem já perdeu a discussão sobre o restaurante, a série, a temperatura do ar-condicionado e o lado da cama. Tudo isso só essa semana.

Marca o casal em que todo mundo sabe quem sempre ganha a discussão. 👇

🛒 Link na bio.

#casal #casamento #humordecasal #caneca #canecaengracada """ + TAGS),
# ------------------------------------------------------------------ 25
dict(dia=25, data="2027-01-13", slug="comunista-de-iphone", formato="Carrossel",
     chip="HUMOR POLÍTICO (SEM PARTIDO, COM DEBOCHE)",
     produto="Comunista de iPhone (camiseta, caneca)",
     slides=[D("comunista-de-iphone"),
             F("camiseta-comunista-de-iphone-m-preta", CAM),
             A("camisetas-e-oversized", "comunista-de-iphone", "escura"),
             F("caneca-comunista-de-iphone-branca", CAN),
             CTA("Muito grito.<br><em>Pouco resultado.</em>", ["camiseta-comunista-de-iphone-m-branca", "caneca-comunista-de-iphone-branca"])],
     legenda="""Comunista de iPhone é igual tosa de porco: muito grito e pouco resultado. 🐷📱

Revolução do proletariado? Sim.
Parcelada em 12x no cartão de crédito? Também.
Story com textão contra o capitalismo? Postado do aparelho de R$ 9 mil.

A gente não escolhe lado, só escolhe a piada. E essa estava ali, dando sopa.

👉 Arrasta: camiseta e caneca. Escolha o meio de produção da sua indignação.

Marca aquele amigo que vai ficar bravo com esse post (pelo iPhone). 👇

🛒 Link na bio.

#humorpolitico #comunista #iphone #debate """ + TAGS),
# ------------------------------------------------------------------ 26
dict(dia=26, data="2027-01-14", slug="criticar-e-facil", formato="Foto única",
     chip="PARA OS CRÍTICOS DE PLANTÃO",
     produto="Caneca Criticar é fácil. Quero ver fazer pior (branca)",
     slides=[F("caneca-criticar-e-facil-branca", CAN)],
     legenda="""Criticar é fácil. ☕

Quero ver fazer pior.

Pro chefe que revisa a sua planilha só pra trocar a cor da fonte. Pro cunhado que é técnico de futebol de sofá. Pro amigo que comenta "eu faria diferente" em tudo que você posta.

A caneca que já responde antes da crítica chegar.

Marca o crítico de plantão do seu grupo. 👇

🛒 Link na bio.

#critica #trabalho #caneca #canecaengracada """ + TAGS),
# ------------------------------------------------------------------ 27
dict(dia=27, data="2027-01-15", slug="as-13-melhores-frases-ja-ditas", formato="Carrossel",
     chip="CONTÉM IRONIA",
     produto="As 13 melhores frases já ditas (camiseta, moletom gola careca, caneca)",
     slides=[F("camiseta-13-melhores-frases-ja-ditas-m-preta", CAM),
             A("camisetas-e-oversized", "13-melhores-frases-ja-ditas", "escura"),
             F("moletom-gola-careca-13-melhores-frases-ja-ditas-m-cinza", MGC),
             F("caneca-13-melhores-frases-ja-ditas-branca", CAN),
             CTA("13 frases.<br><em>Zero sentido.</em>", ["camiseta-13-melhores-frases-ja-ditas-m-branca", "caneca-13-melhores-frases-ja-ditas-branca"])],
     legenda="""As 13 melhores frases já ditas (contém ironia). 📜

"Se tá caro, não compra."
"O conceito de democracia é relativo."
"Bandido rouba celular para tomar uma cervejinha."

... e mais 10 pérolas que alguém realmente disse em público, com microfone ligado e tudo.

A gente só compilou. A culpa é de quem falou. 🤷

👉 Arrasta e lê a estampa inteira de perto (slide 2). Tem camiseta, moletom e caneca.

Comenta qual é a sua favorita. A gente não vai dizer quem falou (você sabe). 👇

🛒 Link na bio.

#humorpolitico #frases #ironia #politica """ + TAGS),
# ------------------------------------------------------------------ 28
dict(dia=28, data="2027-01-16", slug="em-terra-de-olho-quem-tem-cego", formato="Carrossel",
     chip="EXAME DE VISTA (E DE DITADO)",
     produto="Em terra de olho quem tem cego (errei) (camiseta, caneca)",
     slides=[F("camiseta-em-terra-de-olho-quem-tem-cego-m-preta", CAM),
             A("camisetas-e-oversized", "em-terra-de-olho-quem-tem-cego", "escura"),
             F("caneca-em-terra-de-olho-quem-tem-cego-branca", CAN),
             CTA("Leia a última linha.<br><em>Errei.</em>", ["camiseta-em-terra-de-olho-quem-tem-cego-m-branca", "caneca-em-terra-de-olho-quem-tem-cego-preta"])],
     legenda="""Cobre um olho e lê em voz alta: 👁️

Em terra de olho, quem tem cego... 🤔

Errei.

Mas segue sendo a frase mais sábia que você vai ler hoje, porque pelo menos ela admite o erro. Diferente do seu ex.

👉 Arrasta e faz o exame de perto (slide 2). Se leu até a última linha, está aprovado.

Pra quem fala com convicção e confere depois.

Comenta um ditado que você sempre falou errado. A gente não vai rir. Muito. 👇

🛒 Link na bio.

#ditadopopular #errei #sabado """ + TAGS),
# ------------------------------------------------------------------ 29
dict(dia=29, data="2027-01-17", slug="quando-chove-merda-nunca-e-garoa", formato="Carrossel",
     chip="PREVISÃO DO TEMPO: ÁCIDA",
     produto="Quando chove merda nunca é garoa (camiseta, caneca)",
     slides=[F("camiseta-quando-chove-merda-nunca-e-garoa-m-preta", CAM),
             A("camisetas-e-oversized", "quando-chove-merda-nunca-e-garoa", "escura"),
             F("caneca-quando-chove-merda-nunca-e-garoa-branca", CAN),
             CTA("Leva guarda-chuva.<br><em>E a camiseta.</em>", ["camiseta-quando-chove-merda-nunca-e-garoa-m-branca", "caneca-quando-chove-merda-nunca-e-garoa-preta"])],
     legenda="""Previsão para a semana:
☀️ Segunda: boleto
🌧️ Terça: IPVA
⛈️ Quarta: IPTU
🌪️ Quinta: a fatura das férias, que você jurou que estava sob controle

Quando chove merda, nunca é garoa. É temporal com granizo e alerta da Defesa Civil.

Pelo menos você enfrenta a tempestade vestido com honestidade. ☔

👉 Arrasta: camiseta e caneca, com a arte de perto.

Marca quem está precisando de um guarda-chuva emocional. 👇

🛒 Link na bio.

#domingo #janeiro #boletos #vidaadulta """ + TAGS),
# ------------------------------------------------------------------ 30
dict(dia=30, data="2027-01-18", slug="diferenca-de-copyright-e-feminista", formato="Foto única",
     chip="HUMOR ÁCIDO (NÍVEL: CANCELAMENTO)",
     produto="Camiseta Qual a diferença de copyright e uma feminista? (preta)",
     slides=[F("camiseta-diferenca-de-copyright-e-feminista-m-preta", CAM)],
     legenda="""Qual a diferença de copyright e uma feminista? ©️

Copyright tem direitos.

Antes de você digitar o textão: sim, é piada. Sim, a gente também tem a camiseta "Lugar de mulher é onde ela quiser". Aqui a gente debocha de todo mundo, sem exceção, porque igualdade é isso.

Pra quem tem humor ácido e coragem de usar no almoço de domingo.

⚠️ Humor ácido. Não recomendado para pessoas sem senso de humor (ou com advogado).

🛒 Link na bio.

#humoracido #piadaacida #copyright #sarcasmo #roupadedomingo #camisetaengracada #camisetacomfrase"""),
]

# --------------------------------------------------------------------------- VÍDEOS (anúncio)
# Cada vídeo: gancho, 4 cenas (produto + frase) e CTA. 1080x1920, ~15 s.
V = lambda img, frase, tag: dict(img=img + ".jpg", frase=frase, tag=tag)

# Posts avulsos para impulsionar (tráfego pago). Saem em ../anuncios/<pasta>.
# Gerar: SET=anuncios python3 build_posts.py <products> <print-arts> ..
ANUNCIOS = [
dict(pasta="anuncio_2026-12-20_roupa-que-fala-por-voce", data="2026-12-20", slug="roupa-que-fala-por-voce",
     formato="Carrossel (anúncio)",
     chip="VISTA A SUA INDIRETA",
     produto="Mix: camiseta, camiseta feminina, caneca e moletom",
     slides=[CAPA("Roupa que fala<br><em>por você.</em>",
                  ["camiseta-se-nao-puder-ajudar-atrapalhe-m-preta", "camiseta-lugar-de-mulher-e-onde-ela-quiser-f-preta",
                   "caneca-aceita-que-doi-menos-branca", "moletom-gola-careca-desenhista-da-bandeira-do-japao-m-preta"],
                  "Frases que todo mundo pensa. Agora estampadas."),
             F("camiseta-se-nao-puder-ajudar-atrapalhe-m-preta", CAM) | dict(label="PARA O COLEGA DE TRABALHO"),
             F("camiseta-lugar-de-mulher-e-onde-ela-quiser-f-preta", CAM) | dict(label="PARA ELA"),
             F("caneca-aceita-que-doi-menos-branca", CAN) | dict(label="PARA QUEM PERDEU A DISCUSSÃO"),
             F("moletom-gola-careca-desenhista-da-bandeira-do-japao-m-preta", MGC) | dict(label="PARA O PREGUIÇOSO OFICIAL"),
             CTA("Você não falou nada.<br><em>A camiseta falou.</em>",
                 ["camiseta-se-nao-puder-ajudar-atrapalhe-m-preta", "caneca-aceita-que-doi-menos-branca"],
                 "Camisetas, moletons e canecas com frases. Entrega para todo o Brasil.")],
     legenda="""Tem gente que fala o que pensa. Tem gente que veste. 😏

Camisetas, moletons e canecas com as frases que todo mundo pensa e ninguém tem coragem de falar em voz alta:

👔 Pro colega que "só tá dando uma sugestão"
💪 Pra ela, que vai onde quiser
☕ Pra quem perdeu a discussão (aceita que dói menos)
🛋️ Pro preguiçoso oficial da família

Você fica quieto, a estampa fala e ninguém pode dizer que foi você.

👉 Arrasta pro lado e escolhe a sua.
🛒 Link na bio: roupadedomingo.com.br

#frases #indireta #sarcasmo """ + TAGS),
dict(pasta="anuncio_2026-12-20_13-melhores-frases-ja-ditas", data="2026-12-20", slug="13-melhores-frases-ja-ditas",
     formato="Carrossel (anúncio)",
     chip="CONTÉM IRONIA",
     produto="As 13 melhores frases já ditas (camiseta masculina e feminina, moletom, caneca)",
     slides=[CAPA("13 frases ditas em público.<br><em>Com microfone ligado.</em>",
                  ["camiseta-13-melhores-frases-ja-ditas-m-preta", "camiseta-13-melhores-frases-ja-ditas-f-branca",
                   "moletom-gola-careca-13-melhores-frases-ja-ditas-m-cinza", "caneca-13-melhores-frases-ja-ditas-branca"],
                  "A gente só compilou. A culpa é de quem falou."),
             A("camisetas-e-oversized", "13-melhores-frases-ja-ditas", "escura"),
             F("camiseta-13-melhores-frases-ja-ditas-m-preta", CAM) | dict(label="CONTÉM IRONIA"),
             F("camiseta-13-melhores-frases-ja-ditas-f-branca", CAM) | dict(label="TAMBÉM NA VERSÃO FEMININA"),
             F("moletom-gola-careca-13-melhores-frases-ja-ditas-m-cinza", MGC) | dict(label="PRA LER NO FRIO"),
             F("caneca-13-melhores-frases-ja-ditas-branca", CAN) | dict(label="PRA LER NO CAFÉ"),
             CTA("Qual é a<br><em>sua favorita?</em>",
                 ["camiseta-13-melhores-frases-ja-ditas-m-preta", "caneca-13-melhores-frases-ja-ditas-branca"],
                 "Camiseta, moletom e caneca. Entrega para todo o Brasil.")],
     legenda="""13 frases. Todas ditas em público. Com microfone ligado. 🎤

Ninguém inventou nada aqui: alguém falou, alguém gravou, a gente só juntou tudo numa estampa só.

"Se tá caro, não compra."
"O conceito de democracia é relativo."
... e mais 11 pérolas pra você ler de perto (slide 2).

📜 Camiseta (masculina e feminina), moletom e caneca
🗳️ Certeira pro amigo que discute política no grupo da família

👉 Arrasta e escolhe a sua favorita.
🛒 roupadedomingo.com.br

#frases #ironia #humor #politica """ + TAGS),
]

VIDEOS = [
dict(n=1, slug="roupa-que-fala-por-voce", risco=False,
     gancho="Roupa que fala<br><em>o que você não pode.</em>",
     cenas=[V("camiseta-hoje-eu-so-existo-f-preta", "Hoje eu só existo<br>(e olhe lá)", "Camiseta"),
            V("caneca-te-ouvi-so-nao-escutei-branca", "Te ouvi.<br>Só não escutei.", "Caneca"),
            V("camiseta-na-minha-maquina-funciona-m-preta", "Na minha<br>máquina funciona", "Camiseta"),
            V("caneca-evite-acidentes-faca-de-proposito-preta", "Evite acidentes.<br>Faça de propósito", "Caneca")],
     cta="Escolha a sua<br><em>indireta.</em>",
     texto="Roupa que fala o que você não pode falar em voz alta. 😶 Camisetas, moletons e canecas com humor de péssima qualidade (e algodão de ótima). Escolha a sua indireta no site. 👉",
     titulo="Indiretas que você pode vestir", botao="Comprar agora"),
dict(n=2, slug="uma-frase-para-cada-pessoa", risco=False,
     gancho="Todo mundo conhece<br><em>alguém assim.</em>",
     cenas=[V("caneca-criticar-e-facil-branca", "Criticar é fácil.<br>Quero ver fazer pior", "Para o chefe"),
            V("oversized-evite-acidentes-faca-de-proposito", "Evite acidentes.<br>Faça de propósito", "Para o caótico"),
            V("caneca-te-ouvi-so-nao-escutei-branca", "Te ouvi.<br>Só não escutei.", "Para o do áudio"),
            V("camiseta-mais-inutil-que-feriado-no-domingo-m-preta", "Mais inútil que<br>feriado no domingo", "Para o cunhado")],
     cta="Já pensou em<br><em>alguém, né?</em>",
     texto="O chefe, o caótico, o do áudio de 4 minutos, o cunhado: tem uma frase pra cada um. 😏 Canecas, camisetas e oversized com humor de péssima qualidade. Você já pensou em alguém.",
     titulo="Uma frase pra cada pessoa", botao="Comprar agora"),
dict(n=3, slug="para-devs", risco=False,
     gancho="Para quem trabalha<br><em>com tecnologia</em><br>(e com desculpas)",
     cenas=[V("camiseta-na-minha-maquina-funciona-m-preta", "Na minha<br>máquina funciona", "Camiseta"),
            V("oversized-na-minha-maquina-funciona", "Funciona<br>em oversized também", "Oversized"),
            V("caneca-criticar-e-facil-preta", "Criticar é fácil.<br>Quero ver fazer pior", "Pro code review"),
            V("camiseta-se-nao-puder-ajudar-atrapalhe-m-preta", "Se não puder ajudar,<br>atrapalhe", "Camiseta")],
     cta="Deploy de sexta?<br><em>Veste isso.</em>",
     texto="Na minha máquina funciona. 💻 A desculpa oficial da TI agora em camiseta e oversized, com caneca pro code review. Pra daily, pra reunião e pra quando o deploy de sexta der ruim.",
     titulo="A desculpa oficial da TI", botao="Comprar agora"),
dict(n=4, slug="preguica-oficial", risco=False,
     gancho="Coleção<br><em>preguiça oficial</em>",
     cenas=[V("moletom-gola-careca-acordei-disposto-m-cinza", "Acordei disposto<br>(a voltar a dormir)", "Moletom"),
            V("oversized-hoje-eu-so-existo", "Hoje eu só existo<br>(e olhe lá)", "Oversized"),
            V("caneca-desenhista-da-bandeira-do-japao-branca", "Mais preguiçoso que o desenhista<br>da bandeira do Japão", "Caneca"),
            V("camiseta-mais-inutil-que-feriado-no-domingo-m-branca", "Mais inútil que<br>feriado no domingo", "Camiseta")],
     cta="Esforço mínimo.<br><em>Estilo máximo.</em>",
     texto="Pra quem faz o mínimo com orgulho. 😴 Camisetas, moletons e canecas com as frases mais honestas sobre a sua disposição. Compra deitado mesmo, a gente entrega.",
     titulo="Coleção preguiça oficial", botao="Comprar agora"),
dict(n=5, slug="paciencia-zero", risco=False,
     gancho="Nível de paciência:<br><em>0%</em>",
     cenas=[V("camiseta-paciencia-coice-de-porco-m-preta", "Minha paciência está mais<br>curta que coice de porco", "Camiseta"),
            V("camiseta-te-ouvi-so-nao-escutei-f-preta", "Te ouvi.<br>Só não escutei.", "Camiseta"),
            V("caneca-criticar-e-facil-branca", "Criticar é fácil.<br>Quero ver fazer pior", "Caneca"),
            V("caneca-nunca-uma-melhoria-branca", "Nunca uma melhoria.<br>Sempre uma piora", "Caneca")],
     cta="Responda sem<br><em>abrir a boca.</em>",
     texto="Pra quando a paciência acabou, mas a educação ainda não. 🙂 Frases prontas estampadas em camisetas e canecas. Responda sem abrir a boca.",
     titulo="Respostas prontas pra vestir", botao="Comprar agora"),
dict(n=6, slug="ditados-errados", risco=False,
     gancho="Ditados populares<br><em>(quase certos)</em>",
     cenas=[V("camiseta-em-terra-de-olho-quem-tem-cego-m-preta", "Em terra de olho<br>quem tem cego... errei", "Camiseta"),
            V("caneca-eu-prefiro-morrer-do-que-perder-a-vida-branca", "Eu prefiro morrer do<br>que perder a vida!", "Caneca"),
            V("caneca-mais-perdido-que-azeitona-na-boca-de-banguelo-branca", "Mais perdido que azeitona<br>na boca de banguelo", "Caneca"),
            V("camiseta-natural-quanto-luz-do-poste-f-preta", "Tão natural quanto<br>a luz do poste", "Camiseta")],
     cta="Sabedoria popular.<br><em>Com defeito.</em>",
     texto="Sabedoria popular com pequenos defeitos de fabricação. 🤔 Camisetas e canecas com os ditados mais (in)corretos do Brasil.",
     titulo="Ditados populares (quase certos)", botao="Comprar agora"),
dict(n=7, slug="canecas-cafe-com-deboche", risco=False,
     gancho="Café com<br><em>deboche</em>",
     cenas=[V("caneca-aceita-que-doi-menos-branca", "Aceita que dói menos<br>(dói igual)", "Caneca"),
            V("caneca-se-nao-puder-ajudar-atrapalhe-branca", "Se não puder ajudar,<br>atrapalhe", "Caneca"),
            V("caneca-mais-inutil-que-feriado-no-domingo-branca", "Mais inútil que<br>feriado no domingo", "Caneca"),
            V("caneca-bem-no-ano-do-meu-aniversario-branca", "Bem no ano do<br>meu aniversário", "Caneca")],
     cta="Seu café merece<br><em>mais deboche.</em>",
     texto="Seu café merece uma caneca com mais personalidade do que você às 7h da manhã. ☕ Canecas de cerâmica com frases sarcásticas.",
     titulo="Canecas com frases engraçadas", botao="Comprar agora"),
dict(n=8, slug="casais-e-familia", risco=False,
     gancho="Para a família<br><em>(e suas indiretas)</em>",
     cenas=[V("camiseta-a-ultima-palavra-e-minha-em-casa-m-preta", "Em casa a última palavra é<br>sempre minha (sim sra, não sra)", "Para ele"),
            V("camiseta-lugar-de-mulher-e-onde-ela-quiser-f-branca", "Lugar de mulher é...<br>onde ela quiser", "Para ela"),
            V("camiseta-voto-e-secreto-opiniao-nao-m-preta", "Meu voto é secreto.<br>Minha opinião não", "Para o tio"),
            V("caneca-aceita-que-doi-menos-branca", "Aceita que dói menos<br>(dói igual)", "Para todo mundo")],
     cta="Uma indireta para<br><em>cada parente.</em>",
     texto="Uma indireta para cada parente. 👨‍👩‍👧 Camisetas e canecas com frases pra ele, pra ela, pro tio do grupo da família e pra quem perdeu a discussão.",
     titulo="Indiretas para a família inteira", botao="Comprar agora"),
dict(n=9, slug="humor-acido-sem-filtro", risco=True,
     gancho="Humor ácido.<br><em>Sem filtro.</em>",
     cenas=[V("camiseta-teu-cu-m-preta", "Teu cu", "Camiseta"),
            V("camiseta-quando-chove-merda-nunca-e-garoa-m-preta", "Quando chove merda<br>nunca é garoa", "Camiseta"),
            V("caneca-e-de-cair-o-cu-da-bunda-branca", "É de cair o cu<br>da bunda", "Caneca"),
            V("camiseta-se-eu-gostasse-de-mimimi-m-preta", "Se eu gostasse de mimimi<br>eu comprava um gato gago", "Camiseta")],
     cta="Não é pra<br><em>todo mundo.</em>",
     texto="Humor ácido, sem filtro e sem pedir desculpa. ⚠️ Não é pra todo mundo. Se você riu, é pra você.",
     titulo="Humor ácido sem filtro", botao="Comprar agora"),
dict(n=10, slug="humor-acido-nivel-cancelamento", risco=True,
     gancho="Nível de humor:<br><em>cancelamento.</em>",
     cenas=[V("caneca-pra-quem-tem-alzheimer-toda-festa-e-surpresa-branca", "Pra quem tem Alzheimer<br>toda festa é surpresa", "Caneca"),
            V("camiseta-tao-feio-que-a-lagrima-sai-pelo-ouvido-m-preta", "Tão feio que a lágrima<br>sai pelo ouvido", "Camiseta"),
            V("camiseta-comunista-de-iphone-m-preta", "Comunista de iPhone é igual<br>tosa de porco", "Camiseta"),
            V("camiseta-diferenca-de-copyright-e-feminista-m-preta", "Copyright tem<br>direitos", "Camiseta")],
     cta="A gente debocha<br><em>de todo mundo.</em>",
     texto="A gente debocha de todo mundo, igualmente. ⚠️ Humor ácido e político para quem aguenta. Camisetas e canecas no site.",
     titulo="Humor ácido nível cancelamento", botao="Comprar agora"),
]
