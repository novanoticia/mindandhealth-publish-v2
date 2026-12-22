# mindandhealth-publish-v2

[![Versión en main](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fnovanoticia%2Fmindandhealth-publish-v2%2Fmain%2Fplugins%2Fmindandhealth-publish-v2%2Fplugin.json&query=%24.version&prefix=v&label=Versi%C3%B3n%20en%20main&color=blue)](https://github.com/novanoticia/mindandhealth-publish-v2/blob/main/plugins/mindandhealth-publish-v2/plugin.json)
[![Última versión publicada](https://img.shields.io/github/v/release/novanoticia/mindandhealth-publish-v2?display_name=tag&label=%C3%9Altima%20versi%C3%B3n%20publicada&color=green)](https://github.com/novanoticia/mindandhealth-publish-v2/releases/latest)

*Conversational editorial companion skill for Claude — Spanish-first. Ideas crystallize through dialogue into an iterative markdown canvas; the skill never writes to the author's vault.*

Skill de **acompañamiento editorial conversacional** para [Claude](https://claude.com) al servicio de las publicaciones de [mindandhealth.org](https://mindandhealth.org) (Obsidian Publish). Su premisa de diseño: **los artículos no se piden, emergen**. El skill no redacta a demanda; conversa, y solo cuando la conversación cristaliza abre un borrador iterable.

Este repositorio es, además, un **marketplace de plugins de Claude**: contiene el manifiesto `.claude-plugin/marketplace.json` que permite instalarlo directamente desde los ajustes de Claude y mantenerlo sincronizado con cada cambio publicado aquí.

**En esta página:**
[En 3 pasos](#en-3-pasos) · [Cómo funciona](#cómo-funciona) · [Qué no hace](#qué-no-hace-por-diseño) · [Instalación](#instalación) · [Uso](#uso) · [Idiomas](#idiomas--languages--langues) · [Estructura](#estructura) · [Novedades de la v2](#novedades-de-la-v2)

## En 3 pasos

1. **Instálalo** en Claude: **Ajustes → Plugins → Añadir** → `novanoticia/mindandhealth-publish-v2` → **Sincronizar**, e instala `mindandhealth-publish-v2`. Otras vías (Claude Code, ChatGPT, claude.ai, Mistral, Perplexity) en [Instalación](#instalación).
2. **Empieza a conversar**, sin pedir un artículo: «me ronda esta idea…», «pensemos sobre X».
3. **Cuando la idea tenga forma**, pide «saca canvas con lo que llevamos», itera sobre el borrador y copia el resultado a tu vault. Después puedes pedir derivados: newsletter, post o prompt de imagen.

## Cómo funciona

1. **Conversación exploratoria** (modo por defecto). Tema, intuición, duda o lectura. El skill actúa como interlocutor transdisciplinar: contraargumenta, matiza, propone metáforas y referencias.
2. **Cristalización.** Cuando hay tesis, ideas fuerza y una metáfora con peso, el autor pide canvas — o el skill lo sugiere una única vez, sin insistir.
3. **Canvas.** Un bloque markdown vivo *dentro del chat* que recoge lo destilado. No es un archivo en disco.
4. **Iteración por carriles.** Pregunta, sugerencia, petición, exploración, pausa… El canvas solo se reedita ante petición o sugerencia aprobada, siempre con un mini-diff de cambios.
5. **Cierre y derivados.** El autor copia el resultado a su vault de Obsidian. Bajo petición: newsletter de LinkedIn, post de feed y prompt de imagen (ratio 1570:880).

## Qué no hace, por diseño

- No escribe **nunca** en el vault ni en disco: todo vive en la conversación.
- No genera las etiquetas finales ni el bloque YAML de coautoría (los produce el autor con sus propias herramientas).
- No genera imágenes (solo prompts descriptivos) y no publica nada.
- No inventa la existencia ni la URL de artículos previos: si no puede verificarlos, pregunta.
- No precipita hacia la redacción cuando la conversación apenas empieza.

## Instalación

**Como plugin, desde este marketplace (recomendado).** En la app de Claude: **Ajustes → Plugins → Añadir** (añadir marketplace) → escribe `novanoticia/mindandhealth-publish-v2` → **Sincronizar**, e instala el plugin `mindandhealth-publish-v2` desde la lista. Con **"Sincronizar automáticamente"** activado, cada cambio publicado en este repositorio se propaga solo a tu Claude.

**En ChatGPT y otros clientes compatibles con Agent Plugins.**

> **Compatible con [Agent Plugins 1.0.0](https://agent-plugins.org/specification)** — el formato portátil de empaquetado de la Agentic AI Foundation (OpenAI, Amazon,
> Microsoft, Cursor y Vercel, con Google como *core maintainer*).
> El paquete lleva el manifiesto portable `plugin.json` en la raíz del plugin y
> el skill en `plugins/mindandhealth-publish-v2/skills/mindandhealth-publish-v2/SKILL.md`, así que cualquier cliente conformante lo descubre.
>
> **Funciona en ChatGPT.** El skill es texto: instrucciones y criterios, sin
> ejecución local, así que se instala activando **Work** en el selector de ChatGPT y
> añadiéndolo desde **Complementos**, por nombre o por la URL de este repositorio.
> Funciona igual que en Claude. Su frontmatter
> valida contra el conjunto cerrado de [Agent Skills](https://agentskills.io/specification),
> que es lo que ChatGPT, claude.ai y la Skills API exigen para aceptar la subida
> —una clave de más ahí no se ignora, falla con error duro—. Están también en el
> **plan gratuito**, con límites de uso.

**Desde la línea de comandos de Claude Code:**

```
/plugin marketplace add novanoticia/mindandhealth-publish-v2
/plugin install mindandhealth-publish-v2@mindandhealth-publish-v2
```

**Como skill suelto en claude.ai, Mistral o Perplexity (alternativa sin plugins).** Estos clientes no leen marketplaces, pero sí la [Agent Skills Specification](https://agentskills.io/specification) abierta que ya usa este skill. Descarga el zip listo desde **[`/dist/mindandhealth-publish-v2.zip`](dist/mindandhealth-publish-v2.zip)** (o `.skill` para claude.ai) — mismo contenido, sin tener que recortar nada del repo a mano.

- **claude.ai:** Ajustes → Capacidades → Skills → Subir skill → `mindandhealth-publish-v2.skill`.
- **Perplexity:** en un Space, *Add Sources* → sube todos los archivos del zip descomprimido; o en Computer, *Skills → + Create skill*.
- **Mistral / Vibe Work:** el zip se instala tal cual; solo hay que acortar la `description` a menos de 500 caracteres en el propio formulario de instalación (la spec permite hasta 1024; el resto de clientes usa la versión larga). El texto ya recortado está en [`/dist/README.md`](dist/README.md), listo para copiar y pegar.

Con cualquiera de estas vías pierdes la sincronización automática del marketplace; el resto del skill funciona igual.

## Uso

```
/mindandhealth-publish-v2:mindandhealth-publish-v2 [contexto opcional]
```

O en lenguaje natural, que funciona igual con cualquier método de instalación: «pensemos sobre X», «me ronda esta idea», «saca canvas con lo que llevamos», «haz la newsletter del último artículo», «dame el prompt de imagen para este post».

## Idiomas · Languages · Langues

Por defecto nada cambia. Para trabajar en otro idioma, escribe la marca en la primera línea:

| Idioma | Marca | Estado (2026-12-22) |
|---|---|---|
| Español | ninguna o `idioma=es` | original |
| English | `idioma=en` | `borrador-ia` |
| Français | `idioma=fr` | `borrador-ia` |

- **English:** `/mindandhealth-publish-v2:mindandhealth-publish-v2 idioma=en` followed by your idea. Machine translation, not human-reviewed.
- **Français :** `/mindandhealth-publish-v2:mindandhealth-publish-v2 idioma=fr` suivi de ton idée. Traduction automatique, non révisée par une personne.

El idioma del canvas se confirma antes de abrirlo. La marca no traduce un canvas ya abierto ni activa la versión bilingüe: eso se pide aparte.

Para añadir un idioma, copia `references/i18n/en.md` del skill, tradúcelo y añade su código al apartado «Marca de idioma» de `SKILL.md`, a esta tabla y a `IDIOMAS` en `tests/test_idiomas.py`. Si cambias `SKILL.md`, los modos, el protocolo del canvas o el pie ético, revisa las traducciones y actualiza su `fuente-sha256`: `python3 -m unittest discover -s tests` indica el valor esperado.

Para comunicar una vulnerabilidad, consulta [SECURITY.md](SECURITY.md).

## Estructura

```
mindandhealth-publish-v2/                 ← repositorio = marketplace de plugins
├── .claude-plugin/
│   └── marketplace.json                  ← manifiesto del marketplace (lo que Claude lee al añadirlo)
├── plugins/
│   └── mindandhealth-publish-v2/         ← el plugin
│       ├── .claude-plugin/
│       │   └── plugin.json               ← manifiesto del plugin
│       └── skills/
│           └── mindandhealth-publish-v2/ ← el skill
│               ├── SKILL.md              ← orquestador: modelo mental, gates, flujo
│               ├── CHANGELOG.md          ← trazabilidad completa de la v2
│               ├── modes/                ← conversar · generate · refine · transform · pipeline
│               ├── references/           ← protocolo de canvas (fuente canónica), voz editorial,
│               │                            YAML, pie ético, mapa temático, orquestación de modelos,
│               │                            textos en inglés y francés (i18n/)
│               └── derivatives/          ← newsletter LinkedIn · post de feed · banner 1570:880
├── dist/                                  ← skill suelto para clientes sin plugins
│   ├── README.md                         ← instrucciones por cliente (Mistral/Perplexity/claude.ai)
│   ├── mindandhealth-publish-v2.zip      ← Perplexity y estándar de la spec
│   └── mindandhealth-publish-v2.skill    ← claude.ai
├── scripts/
│   └── build_dist.py                     ← valida el skill y regenera los paquetes de /dist
├── tests/
│   └── test_idiomas.py                   ← vigila que las traducciones sigan al skill
├── .github/workflows/
│   └── dist.yml                          ← lo ejecuta solo en cada cambio del skill
├── README.md
├── SECURITY.md
└── LICENSE
```

## Entornos y portabilidad

El skill declara un **gate de entorno** explícito: con acceso de lectura al sistema de archivos (Claude Code, Desktop, Cowork) puede verificar artículos del vault; sin él (claude.ai, otros asistentes), pide el material al autor en lugar de suponerlo. En entornos con mecanismo de subagentes admite **delegación opcional** de tramos pesados a un modelo frontera, con contrato heredado y *fallback* al modelo de la sesión — nunca simula una delegación que no ocurrió. La `description` del frontmatter se mantiene bajo 1024 bytes UTF-8 para conservar la portabilidad a otros ecosistemas de skills.

## Novedades de la v2

Versión auditada (protocolo de auditoría estructurada con calibración de confianza) y mejorada respecto al skill original:

- Ratio de imagen unificado en **1570:880** con fuente canónica declarada.
- Ruta personal del vault eliminada; sustituida por el gate de entorno.
- Pie ético con **variación controlada**: cuatro invariantes fijos, redacción fresca en cada artículo.
- Nota de vigencia en el mapa temático (anti-alucinación de enlaces internos).
- Nueva referencia de orquestación de modelos.
- Distribución como **marketplace de plugins** con sincronización automática desde GitHub.
- Empaquetado suelto en `/dist/` para clientes sin plugins que sí siguen la Agent Skills Spec (**Mistral**, **Perplexity**), sin reescritura del skill.
- Paquetes de `/dist` **regenerados automáticamente** por integración continua, con validación previa del skill (nombre único, frontmatter, longitud de `description`, coherencia de versiones).

Detalle completo, con identificadores de hallazgo y fix, en [CHANGELOG.md](plugins/mindandhealth-publish-v2/skills/mindandhealth-publish-v2/CHANGELOG.md).

## Contexto del proyecto

Este skill sirve al proyecto editorial de **Pablo Rodríguez López** en [mindandhealth.org](https://mindandhealth.org), que trabaja con criterios públicos de coautoría humano-IA. Referencia: el [manifiesto editorial ético](https://mindandhealth.org/website/ethical-editorial-manifesto) del sitio.

## Licencia

[Apache-2.0](LICENSE). El skill es de propósito personal pero su estructura (gate de entorno, variación controlada del pie ético, orquestación opcional, distribución como marketplace) es reutilizable como patrón para otros skills editoriales.

---

*Este README y el skill que documenta han sido elaborados con asistencia de IA bajo supervisión humana. Requieren revisión humana antes de basar decisiones en ellos.*
