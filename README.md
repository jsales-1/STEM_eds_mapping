<h1><p align='center'>STEM_eds_mapping</p></h1>

<h4><p align='justify'>Este repositório foi desenvolvido no contexto de análise de dados de STEM/EDS (Scanning Transmission Electron Microscopy acoplada à Energy-Dispersive X-ray Spectroscopy), com o objetivo de tratar os arquivos <code>.CSV</code> e <code>.PNG</code> exportados pelo software <strong>AZtec</strong> (Oxford Instruments) e gerar visualizações dos mapeamentos elementares. O fluxo de processamento inclui o cálculo da resolução espacial a partir da barra de escala e a exibição dos mapas elementares — individualmente, em matriz ou sobrepostos à imagem de elétrons. <br> Os dados experimentais foram obtidos em um microscópio eletrônico de transmissão <strong>JEOL 2100</strong> equipado com detector <strong>Oxford EDS</strong>. Os arquivos de mapeamento elementar (mapas de intensidade por elemento, em formato <code>.CSV</code>) e as imagens de elétrons (<code>.PNG</code>) foram exportados pelo software <strong>AZtec</strong> (Oxford Instruments). As amostras analisadas são provenientes de alunos da <strong>Ilum Escola de Ciências</strong>.</p></h4>

<h2><p align='center'>Estrutura do Repositório</p></h2>

<pre>
STEM_eds_mapping/
│
├── Exemplos de plot de EDS mapping/
│   ├── __pycache__/
│   ├── Au_polydisperse_nanoparticles_EDS_mapping/
│   │   ├── Dados Exemplo/
│   │   ├── Imagens/Resultados/
│   │   └── au_eds_mapping.ipynb
│   ├── mos2_composite_EDS_mapping/
│   └── sio2_nanoparticles_EDS_mapping/
│       ├── Dados Exemplo/
│       ├── Imagens/
│       └── sio2_eds_mapping.ipynb
├── functions.py
│
├── Jupyter Notebook Detalhado/
│   ├── Dados Exemplo/
│   ├── Imagens/
│   └── notebook detalhado.ipynb
│
└── README.md
</pre>

<h4><p align='justify'>
A pasta <strong>Jupyter Notebook Detalhado</strong> contém o notebook <code>notebook detalhado.ipynb</code>, que explica em detalhes o que cada função faz. A pasta <strong>Exemplos de plot de EDS mapping</strong> reúne notebooks de exemplo mais gerais, voltados para quem pretende apenas utilizar as funções. O arquivo <code>functions.py</code> contém apenas as funções utilizadas nos exemplos, que basicamente são notebooks que importam essas funções e as utilizam.
</p></h4>

<h2><p align='center'>Exemplos de Plot</p></h2>

<h4><p align='justify'>
A seguir são apresentados alguns exemplos de visualização gerados pelos notebooks de exemplo. As funções permitem exibir os mapas elementares em matriz, sobrepostos à imagem de elétrons (overlay), com tema claro ou escuro, além de salvar cada mapa individualmente.
</p></h4>

<h3><p align='center'>Nanopartículas de SiO₂ — Bruna Fujihashi e Giovanni Moreira (turma 26)</p></h3>

<h4><p align='justify'>
Exemplos gerados pelo notebook <code>sio2_eds_mapping.ipynb</code> para a amostra de nanopartículas de SiO₂, produzida pelos alunos <strong>Bruna Fujihashi</strong> e <strong>Giovanni Moreira</strong> (turma 26).
</p></h4>

<p align="center">
  <img src="./Exemplos%20de%20plot%20de%20EDS%20mapping/sio2_nanoparticles_EDS_mapping/Imagens/Resultados/overlay_eds_sobreposicao.png" width="450"><br>
  <em>Figura 1 – Sobreposição (overlay) dos mapas elementares de Si (azul), O (vermelho) e C (verde) sobre a imagem de elétrons, com barra de escala em nanômetros e legenda dos elementos.</em>
</p>

<p align="center">
  <img src="./Exemplos%20de%20plot%20de%20EDS%20mapping/sio2_nanoparticles_EDS_mapping/Imagens/Resultados/mapeamento_eds_claro_matriz.png" width="380">
  <img src="./Exemplos%20de%20plot%20de%20EDS%20mapping/sio2_nanoparticles_EDS_mapping/Imagens/Resultados/mapeamento_eds_matriz.png" width="380"><br>
  <em>Figura 2 – Matriz de mapas elementares exibida com tema claro (à esquerda: fundo branco, textos e bordas pretos) e tema escuro (à direita: fundo preto, textos e bordas brancos). A função <code>plotar_imagens</code> permite alternar entre os temas <code>"claro"</code> e <code>"escuro"</code>.</em>
</p>

<p align="center">
  <img src="./Exemplos%20de%20plot%20de%20EDS%20mapping/sio2_nanoparticles_EDS_mapping/Imagens/Resultados/mapeamento_eds_Silício__Si_.png" width="350"><br>
  <em>Figura 3 – Mapa elementar do silício (Si) salvo individualmente. A opção <code>salvar="individual"</code> (ou <code>"ambos"</code>) permite exportar cada mapa em um arquivo PNG separado, com barra de escala e título próprios.</em>
</p>

<h3><p align='center'>Nanopartículas de Ouro (Au) — Eloisa Amador e Giovana Martins (turma 26)</p></h3>

<h4><p align='justify'>
Exemplo gerado pelo notebook <code>au_eds_mapping.ipynb</code> para a amostra de nanopartículas polidispersas de ouro (Au), produzida pelas alunas <strong>Eloisa Amador</strong> e <strong>Giovana Martins</strong> (turma 26).
</p></h4>

<p align="center">
  <img src="./Exemplos%20de%20plot%20de%20EDS%20mapping/Au_polydisperse_nanoparticles_EDS_mapping/Imagens/Resultados/mapeamento_eds_matriz.png" width="450"><br>
  <em>Figura 4 – Matriz de mapas elementares por EDS para a amostra de nanopartículas de ouro (Au), exibindo a imagem de elétrons e os mapas dos elementos identificados na amostra, com barras de escala em nanômetros.</em>
</p>

<h2><p align='center'>Sobre o Autor e Considerações Finais</p></h2>

<h4><p align='justify'>
Sou um ex-aluno da Ilum Escola de Ciências e atualmente trabalho como analista de laboratório, operando um microscópio eletrônico de transmissão. O material foi desenvolvido com o intuito de facilitar o dia a dia de alunos da Ilum que precisarão tratar dados de STEM/EDS em suas pesquisas e projetos. <br>
O código foi pensado para ser aberto e didático: <strong>encorajo que você explore o código a fundo, compreenda cada etapa e faça as edições que considerar necessárias</strong>. Sinta-se à vontade para adaptar as funções, os parâmetros, os temas e os formatos de saída às suas próprias necessidades. Tenho plena confiança na capacidade dos alunos da Ilum de entender o funcionamento do código e de modificá-lo livremente, o tornando cada vez mais adequado aos seus objetivos.
</p></h4>