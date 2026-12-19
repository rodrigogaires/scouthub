# Scout Hub

Dashboard de scouting em azul claro, estilo Sofascore, com 10 rankings (top 5 expansível para top 20) e filtro por posição nas listas fora da Europa e nas Séries A, B e C.

## Listas
1. Artilheiros sul-americanos nas 25 ligas europeias
2. Sul-americanos por rating (Europa)
3. Sul-americanos sub-23 por rating (Europa)
4. Ex-Grêmio por rating (Europa)
5. Ex-Cruzeiro por rating (Europa)
6. Sul-americanos fora da Europa, por posição
7. Até 25 anos nas Séries A, B e C, por posição
8. Top 20 brasileiros por valor de mercado, sem seleção principal
9. Top 20 do mundo por valor de mercado, 24+, sem seleção principal
10. Top 20 do mundo por valor de mercado, sem as top 5 ligas

## Cores de rating
7,50+ roxo · 7,00 a 7,49 verde · 6,90 a 6,99 laranja · abaixo de 6,90 vermelho

## Estrutura
- `src/Main.dc.html`: página e dados embutidos
- `src/canvas.json`: configuração do canvas
- `docs/METODO.md`: método e limites

## Fontes
Transfermarkt, Sofascore, ogol. Dados de 18 e 19/12/2026.

## Publicar no Vercel
`index.html` na raiz é a página autônoma. Para regenerar a partir do canvas: `python3 build.py`.
