---
title: "API de MetaTrader 4 — SDK de Ruby"
description: "Conecta aplicaciones de Ruby con MetaTrader 4 mediante MetaRPC. Consulta cuentas y cotizaciones, usa gRPC y conoce las opciones de copia de operaciones."
hide:
  - navigation
  - toc
---

# API de MetaTrader 4 — SDK de Ruby

> **Identificador de sesión:** al conectar mediante `connect` / `connect_ex`, el servidor devuelve un GUID en `terminal_instance_guid`. El SDK utiliza esa sesión en las solicitudes posteriores; no necesitas obtener un identificador de terminal antes de conectar.

!!! info "Integra MT4 con MetaRPC"

    MetaRPC ofrece APIs e infraestructura de terminales alojados para desarrolladores. Puedes desarrollar tu cliente en Windows, macOS o Linux, según los requisitos del SDK. Tú controlas tus cuentas del bróker y las decisiones de operación. MetaRPC no invierte ni custodia o gestiona los fondos de negociación de los clientes.

    Los servicios alojados son de pago. Empieza con una cuenta demo y verifica las funciones que necesita tu integración antes de utilizar una cuenta real.

    [Configuración de la API y precios](https://mrpc.pro/start/api?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_sdk_discovery&utm_content=rubymt4_setup)

    [Probar la API en el navegador](https://mrpc.pro/api?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_sdk_discovery&utm_content=rubymt4_playground#live-code)

    [Explorar la copia de operaciones](https://mrpc.pro/start/copier?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_sdk_discovery&utm_content=rubymt4_copier)

    **SDK en versión preliminar:** comprueba los métodos compatibles y las limitaciones de este SDK. La disponibilidad de una guía no significa que todas las funciones estén listas para producción.

> Esta página está en español. Las guías y referencias enlazadas del SDK siguen en inglés; las páginas sin traducir lo indican y enlazan al original.

[Ver el ejemplo REST de MT4 en Ruby](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-es-ruby%22). No introduzcas claves en LiveCodes. [Conecta un terminal de demostración MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=es&utm_source=github&utm_medium=referral&utm_campaign=mt4_first_read&utm_content=rubymt4_es) y ejecuta el código en un entorno privado para comprobar el estado HTTP.

<div class="hx-wrap" markdown="0">
<div class="hx-hero">
<p class="hx-sub">Cliente de Ruby para MetaTrader 4 mediante gRPC: conexión, datos de cuenta, cotizaciones y solicitudes de operaciones controladas por tu aplicación.</p>
<div class="hx-stats">
<div class="hx-stat"><span class="hx-statV">3</span><span class="hx-statL">Capas de la API</span></div>
<div class="hx-stat"><span class="hx-statV">gRPC</span><span class="hx-statL">protobuf + TLS</span></div>
<div class="hx-stat"><span class="hx-statV">MT4</span><span class="hx-statL">Terminal alojado</span></div>
<div class="hx-stat"><span class="hx-statV">Ruby</span><span class="hx-statL">gem</span></div>
</div>
</div>
<div class="hx-cards hx-cards-4">
<a href="All_Guides/Your_First_Project/" class="hx-gc hx-orange">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">Primeros pasos</div>
<div class="hx-gcTitle">Tu primer proyecto</div>
<p class="hx-gcDesc">Configura el cliente, conecta una cuenta demo y consulta sus datos. Revisa el ejemplo completo antes de ejecutar órdenes.</p>
<div class="hx-gcCount">configuración · cuenta demo</div>
</div>
</a>
<a href="All_Guides/GETTING_STARTED/" class="hx-gc hx-blue">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">Aprender</div>
<div class="hx-gcTitle">Guía de inicio</div>
<p class="hx-gcDesc">Instalación, clave de API, conexión y organización del SDK: los requisitos para empezar con tu aplicación.</p>
<div class="hx-gcCount">instalación · autenticación</div>
</div>
</a>
<a href="All_Guides/PROJECT_MAP/" class="hx-gc hx-purple">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">Arquitectura</div>
<div class="hx-gcTitle">Mapa del proyecto</div>
<p class="hx-gcDesc">Dónde están los archivos y cómo se relacionan las capas de bajo, medio y alto nivel.</p>
<div class="hx-gcCount">estructura · capas</div>
</div>
</a>
<a href="All_Guides/SDK_Ecosystem/" class="hx-gc hx-pink">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">Integraciones</div>
<div class="hx-gcTitle">Copia de operaciones</div>
<p class="hx-gcDesc">Cómo combinar RubyMT4 con RubyCopier para copiar operaciones entre una cuenta de origen y sus seguidoras. Comprueba los volúmenes y símbolos en demo.</p>
<div class="hx-gcCount">origen → seguidoras</div>
</div>
</a>
</div>
<div class="hx-cards">
<a href="MT4Account/MT4Account.Master.Overview/" class="hx-gc hx-teal">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">Referencia · bajo nivel</div>
<div class="hx-gcTitle">MT4Account</div>
<p class="hx-gcDesc">Acceso directo a gRPC y protobuf para controlar las solicitudes y examinar las respuestas.</p>
<div class="hx-gcCount">gRPC · protobuf</div>
</div>
</a>
<a href="MT4Service/MT4Service.Overview/" class="hx-gc hx-rose">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">Referencia · nivel intermedio</div>
<div class="hx-gcTitle">MT4Service</div>
<p class="hx-gcDesc">Una interfaz sobre MT4Account con argumentos sencillos y objetos de respuesta para tu aplicación.</p>
<div class="hx-gcCount">argumentos · respuestas</div>
</div>
</a>
<a href="MT4Sugar/MT4Sugar.API_Overview/" class="hx-gc hx-green">
<div class="hx-gcTop"></div>
<div class="hx-gcBody">
<div class="hx-gcTag">Referencia · alto nivel</div>
<div class="hx-gcTitle">MT4Sugar</div>
<p class="hx-gcDesc">Funciones auxiliares para operaciones habituales y cálculo de tamaños. Verifica los resultados y las restricciones del bróker.</p>
<div class="hx-gcCount">funciones auxiliares · tamaños</div>
</div>
</a>
</div>
</div>
