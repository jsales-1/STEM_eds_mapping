<h1><p align='center'>STEM_eds_mapping</p></h1>

<h4><p align='justify'>Este repositório consiste no tratamento de arquivos <code>.CSV</code> e <code>.PNG</code> para a realização da exibição de mapeamentos de EDS (Energy-Dispersive X-ray Spectroscopy). O objetivo é processar os dados brutos exportados do software de aquisição, calcular a resolução espacial a partir da barra de escala e gerar visualizações dos mapas elementares — individualmente, em matriz ou sobrepostos à imagem de elétrons. <br> Os dados experimentais foram obtidos em um microscópio eletrônico de transmissão <strong>JEOL 2100</strong> equipado com detector <strong>Oxford EDS</strong>. Os arquivos de mapeamento elementar (mapas de intensidade por elemento, em formato <code>.CSV</code>) e as imagens de elétrons (<code>.PNG</code>) foram exportados pelo software <strong>AZtec</strong> (Oxford Instruments).</p></h4>

<h2><p align='center'>Estrutura do Repositório</p></h2>

<pre>
STEM_eds_mapping/
│
├── Exemplos de plot de EDS mapping/
│   ├── __pycache__/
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
A seguir são apresentados alguns exemplos de visualização gerados pelo notebook <code>sio2_eds_mapping.ipynb</code> para a amostra de nanopartículas de SiO₂, produzida pelos alunos <strong>Bruna Fujihashi</strong> e <strong>Giovanni Moreira</strong> (turma 26). As funções permitem exibir os mapas elementares em matriz, sobrepostos à imagem de elétrons (overlay), com tema claro ou escuro, além de salvar cada mapa individualmente.
</p></h4>

<h3><p align='center'>Sobreposição dos Mapas Elementares (Overlay)</p></h3>

<p align="center">
  <img src="./Exemplos%20de%20plot%20de%20EDS%20mapping/sio2_nanoparticles_EDS_mapping/Imagens/Resultados/overlay_eds_sobreposicao.png" width="450"><br>
  <em>Figura 1 – Sobreposição (overlay) dos mapas elementares de Si (azul), O (vermelho) e C (verde) sobre a imagem de elétrons, com barra de escala em nanômetros e legenda dos elementos.</em>
</p>

<h3><p align='center'>Matriz de Mapas Elementares — Tema Claro vs. Tema Escuro</p></h3>

<p align="center">
  <img src="./Exemplos%20de%20plot%20de%20EDS%20mapping/sio2_nanoparticles_EDS_mapping/Imagens/Resultados/mapeamento_eds_claro_matriz.png" width="380">
  <img src="./Exemplos%20de%20plot%20de%20EDS%20mapping/sio2_nanoparticles_EDS_mapping/Imagens/Resultados/mapeamento_eds_matriz.png" width="380"><br>
  <em>Figura 2 – Matriz de mapas elementares exibida com tema claro (à esquerda: fundo branco, textos e bordas pretos) e tema escuro (à direita: fundo preto, textos e bordas brancos). A função <code>plotar_imagens</code> permite alternar entre os temas <code>"claro"</code> e <code>"escuro"</code>.</em>
</p>

<h3><p align='center'>Mapa Individual — Silício (Si)</p></h3>

<p align="center">
  <img src="./Exemplos%20de%20plot%20de%20EDS%20mapping/sio2_nanoparticles_EDS_mapping/Imagens/Resultados/mapeamento_eds_Silício__Si_.png" width="350"><br>
  <em>Figura 3 – Mapa elementar do silício (Si) salvo individualmente. A opção <code>salvar="individual"</code> (ou <code>"ambos"</code>) permite exportar cada mapa em um arquivo PNG separado, com barra de escala e título próprios.</em>
</p>