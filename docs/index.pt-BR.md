---
title: "API do MetaTrader 4 — SDK para Ruby"
description: "Conecte aplicações Ruby ao MetaTrader 4 com a MetaRPC. Consulte contas e cotações, integre via gRPC e conheça as opções de cópia de operações."
hide:
  - navigation
  - toc
---

# API do MetaTrader 4 — SDK para Ruby

> **Identificador da sessão:** ao conectar por `connect` / `connect_ex`, o servidor retorna um GUID em `terminal_instance_guid`. O SDK usa essa sessão nas solicitações seguintes; não é necessário obter um identificador de terminal antes de conectar.

!!! info "Integre o MT4 com a MetaRPC"

    A MetaRPC fornece APIs e infraestrutura de terminais hospedados para desenvolvedores. Você pode desenvolver seu cliente em Windows, macOS ou Linux, conforme os requisitos do SDK. Você controla suas contas na corretora e suas decisões de negociação. A MetaRPC não investe, custodia nem gerencia os recursos de negociação dos clientes.

    Os serviços hospedados são pagos. Comece com uma conta demo e verifique os recursos necessários à sua integração antes de utilizar uma conta real.

    [Configuração da API e preços](https://mrpc.pro/start/api?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_sdk_discovery&utm_content=rubymt4_setup)

    [Experimentar a API no navegador](https://mrpc.pro/api?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_sdk_discovery&utm_content=rubymt4_playground#live-code)

    [Conhecer a cópia de operações](https://mrpc.pro/start/copier?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_sdk_discovery&utm_content=rubymt4_copier)

    **SDK em versão preliminar:** confira os métodos compatíveis e as limitações deste SDK. A existência de um guia não significa que todos os recursos estejam prontos para uso em produção.

> Esta página está em português. Os guias e as referências do SDK acessíveis pelos links ainda estão em inglês; as páginas sem tradução informam isso e indicam o original.

[Ver o exemplo REST do MT4 em Ruby](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-pt-ruby%22). Nunca insira chaves no LiveCodes. [Conecte um terminal de demonstração MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=mt4_first_read&utm_content=rubymt4_pt) e execute o código em um ambiente privado para conferir o status HTTP.

<div class="hx-wrap" markdown="0">
<div class="hx-hero">
<p class="hx-sub">Cliente Ruby para MetaTrader 4 via gRPC: conexão, dados da conta, cotações e solicitações de negociação controladas pela sua aplicação.</p>
<div class="hx-stats">
<div class="hx-stat"><span class="hx-statV">3</span><span class="hx-statL">Camadas da API</span></div>
<div class="hx-stat"><span class="hx-statV">gRPC</span><span class="hx-statL">protobuf + TLS</span></div>
<div class="hx-stat"><span class="hx-statV">MT4</span><span class="hx-statL">Terminal hospedado</span></div>
<div class="hx-stat"><span class="hx-statV">Ruby</span><span class="hx-statL">gem</span></div>
</div>
</div>
<div class="hx-cards hx-cards-4">
<a href="All_Guides/Your_First_Project/" class="hx-gc hx-orange">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">Primeiros passos</div>
<div class="hx-gcTitle">Seu primeiro projeto</div>
<p class="hx-gcDesc">Configure o cliente, conecte uma conta demo e consulte os dados. Revise o exemplo completo antes de executar ordens.</p>
<div class="hx-gcCount">configuração · conta demo</div>
</div>
</a>
<a href="All_Guides/GETTING_STARTED/" class="hx-gc hx-blue">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">Aprender</div>
<div class="hx-gcTitle">Guia de introdução</div>
<p class="hx-gcDesc">Instalação, chave de API, conexão e organização do SDK: os requisitos para começar a desenvolver sua aplicação.</p>
<div class="hx-gcCount">instalação · autenticação</div>
</div>
</a>
<a href="All_Guides/PROJECT_MAP/" class="hx-gc hx-purple">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">Arquitetura</div>
<div class="hx-gcTitle">Mapa do projeto</div>
<p class="hx-gcDesc">Veja onde ficam os arquivos e como as camadas de baixo, médio e alto nível se relacionam.</p>
<div class="hx-gcCount">estrutura · camadas</div>
</div>
</a>
<a href="All_Guides/SDK_Ecosystem/" class="hx-gc hx-pink">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">Integrações</div>
<div class="hx-gcTitle">Cópia de operações</div>
<p class="hx-gcDesc">Como combinar RubyMT4 com RubyCopier para copiar operações de uma conta de origem para as seguidoras. Confira volumes e símbolos em contas demo.</p>
<div class="hx-gcCount">origem → seguidoras</div>
</div>
</a>
</div>
<div class="hx-cards">
<a href="MT4Account/MT4Account.Master.Overview/" class="hx-gc hx-teal">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">Referência · baixo nível</div>
<div class="hx-gcTitle">MT4Account</div>
<p class="hx-gcDesc">Acesso direto a gRPC e protobuf para controlar as solicitações e examinar as respostas.</p>
<div class="hx-gcCount">gRPC · protobuf</div>
</div>
</a>
<a href="MT4Service/MT4Service.Overview/" class="hx-gc hx-rose">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">Referência · nível intermediário</div>
<div class="hx-gcTitle">MT4Service</div>
<p class="hx-gcDesc">Uma interface sobre MT4Account com argumentos simples e objetos de resposta para sua aplicação.</p>
<div class="hx-gcCount">argumentos · respostas</div>
</div>
</a>
<a href="MT4Sugar/MT4Sugar.API_Overview/" class="hx-gc hx-green">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">Referência · alto nível</div>
<div class="hx-gcTitle">MT4Sugar</div>
<p class="hx-gcDesc">Funções auxiliares para operações comuns e cálculo de volumes. Verifique os resultados e as restrições da corretora.</p>
<div class="hx-gcCount">funções auxiliares · volumes</div>
</div>
</a>
</div>
</div>
