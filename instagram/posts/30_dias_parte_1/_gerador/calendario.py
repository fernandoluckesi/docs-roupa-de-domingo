import datetime as dt
from posts30 import POSTS
D=["segunda","terça","quarta","quinta","sexta","sábado","domingo"]
L=["CALENDÁRIO INSTAGRAM - ROUPA DE DOMINGO - 30 DIAS (PARTE 1)",
"Período: 13/12/2026 (domingo) a 11/01/2027 (segunda) | 1 post por dia, sugestão 19h",
f"Formatos: {sum(p['formato']=='Carrossel' for p in POSTS)} carrosséis + {sum(p['formato']!='Carrossel' for p in POSTS)} fotos únicas | todas as imagens 1080x1350 (feed 4:5)",
"8 carrosséis abrem com foto realista da camiseta dobrada (dias 04, 09, 11, 15, 17, 19, 23 e 28).",
"Cada pasta dia-XX tem as imagens numeradas na ordem de postagem e o legenda.txt pronto para copiar.",
"Vídeos de anúncio pago: pasta videos-anuncios (ver textos-dos-anuncios.txt).",
"Para regerar ou editar: pasta _gerador (LEIA-ME.txt).",""]
L.append(f"{'DIA':<5}{'DATA':<12}{'SEMANA':<9}{'FORMATO':<15}{'TEMA':<45}PRODUTO")
for p in POSTS:
  d=dt.date.fromisoformat(p['data']); n=len(p['slides'])
  f=p['formato']+(f' ({n})' if n>1 else '')
  L.append(f"{p['dia']:02d}   {d.strftime('%d/%m/%Y')}  {D[d.weekday()]:<9}{f:<15}{p['chip'][:44]:<45}{p['produto']}")
L+=["","OBSERVAÇÕES",
"- Dias 14, 16, 21, 24, 25 e 28 são de humor ácido/político pesado: bons para engajamento orgânico, evite impulsionar.",
"- Dia 06 (guia de amigo secreto) e dia 12 (kit da ceia) são os melhores para impulsionar no período de Natal.",
"- Confira prazos de entrega para o Natal antes de postar os dias 06 e 11; as legendas não prometem data."]
open('out/CALENDARIO.txt','w',encoding='utf-8').write("\n".join(L))
