import os
import datetime as dt
from posts30 import POSTS
DOB=[f"{p['dia']:02d}" for p in POSTS if p["slides"][0]["t"]=="dobrada"]
D=["segunda","terça","quarta","quinta","sexta","sábado","domingo"]
L=["CALENDÁRIO INSTAGRAM - ROUPA DE DOMINGO - 30 DIAS (PARTE 1)",
"Período: 18/12/2026 (sexta) a 16/01/2027 (sábado) | 1 post por dia, sugestão 19h",
f"Formatos: {sum(p['formato']=='Carrossel' for p in POSTS)} carrosséis + {sum(p['formato']!='Carrossel' for p in POSTS)} fotos únicas | todas as imagens 1080x1350 (feed 4:5)",
f"{len(DOB)} carrosséis abrem com foto realista da camiseta dobrada (dias {', '.join(DOB[:-1])} e {DOB[-1]}).",
"Cada pasta dia-XX tem as imagens numeradas na ordem de postagem e o legenda.txt pronto para copiar.",
"Vídeos de anúncio pago: pasta videos-anuncios (ver textos-dos-anuncios.txt).",
"Para regerar ou editar: pasta _gerador (LEIA-ME.txt).",""]
L.append(f"{'DIA':<5}{'DATA':<12}{'SEMANA':<9}{'FORMATO':<15}{'TEMA':<45}PRODUTO")
for p in POSTS:
  d=dt.date.fromisoformat(p['data']); n=len(p['slides'])
  f=p['formato']+(f' ({n})' if n>1 else '')
  L.append(f"{p['dia']:02d}   {d.strftime('%d/%m/%Y')}  {D[d.weekday()]:<9}{f:<15}{p['chip'][:44]:<45}{p['produto']}")
L+=["","OBSERVAÇÕES",
"- Dias 09, 11, 16, 19, 20, 23, 27 e 29 são de humor ácido/político pesado: bons para engajamento orgânico, evite impulsionar.",
"- Dia 01 (guia de amigo secreto) e dia 07 (kit da ceia) são os melhores para impulsionar no período de Natal.",
"- Posts avulsos para impulsionar (tráfego pago): pasta anuncios.",
"- Confira prazos de entrega para o Natal antes de postar os dias 01 e 06; as legendas não prometem data.",
"- Cronograma refeito em 18/12/2026: os posts de Natal, Réveillon e volta ao trabalho ficaram nas datas; os demais foram remanejados."]
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'CALENDARIO.txt'),'w',encoding='utf-8').write("\n".join(L))
