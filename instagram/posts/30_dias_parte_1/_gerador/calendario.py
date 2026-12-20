import os
import datetime as dt
from posts30 import POSTS
DOB=[f"{p['dia']:02d}" for p in POSTS if p["slides"][0]["t"]=="dobrada"]
D=["segunda","terça","quarta","quinta","sexta","sábado","domingo"]
L=["CALENDÁRIO INSTAGRAM - ROUPA DE DOMINGO - 30 DIAS (PARTE 1)",
"Período: 20/12/2026 (domingo) a 18/01/2027 (segunda) | 1 post por dia, sugestão 19h",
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
"- Dias 09, 14, 17, 18, 21, 25, 27 e 30 são de humor ácido/político pesado: bons para engajamento orgânico, evite impulsionar.",
"- Dia 01 (feriado no domingo) e dia 04 (áudio de 4 minutos) são os melhores para impulsionar: servem para todo mundo.",
"- Posts avulsos para impulsionar (tráfego pago): pasta anuncios.",
"- Nenhum post fala de Natal, ceia ou amigo secreto: não daria tempo de entregar.",
"- Cronograma refeito em 19/12/2026 para começar no dia 20: 11 frases com arte nova e o lançamento das piadas políticas (dia 17)."]
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'CALENDARIO.txt'),'w',encoding='utf-8').write("\n".join(L))
