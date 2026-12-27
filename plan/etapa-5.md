# Etapa 5: LLM, prompts y APIs

Proyecto: **Extractor de datos de facturas**


## Semana 20: Qué hay dentro de un LLM

- `d115` **Cómo se entrena un LLM, parte 1**. Clase: [Karpathy: Deep Dive into LLMs](https://www.youtube.com/watch?v=7xTGNNLPyMI). Práctica: Mira la primera hora y toma notas.
- `d116` **Cómo se entrena un LLM, parte 2**. Clase: [Karpathy: Deep Dive into LLMs](https://www.youtube.com/watch?v=7xTGNNLPyMI). Práctica: Mira la segunda hora y toma notas.
- `d117` **Cómo se entrena un LLM, parte 3**. Clase: [Karpathy: Deep Dive into LLMs](https://www.youtube.com/watch?v=7xTGNNLPyMI). Práctica: Termina y explica por qué alucinan.
- `d118` **Tokens**. Clase: [Tiktokenizer](https://tiktokenizer.vercel.app/). Práctica: Compara un texto en español y en inglés.
- `d119` **Atención y transformers**. Clase: [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/). Práctica: Explica la atención en 5 líneas.
- `d120` **Transformer interactivo**. Clase: [Transformer Explainer](https://poloclub.github.io/transformer-explainer/). Práctica: Cambia la temperatura y anota qué ocurre.

## Semana 21: Construye un GPT

- `d121` **Let's build GPT, parte 1**. Clase: [Karpathy: Let's build GPT](https://www.youtube.com/watch?v=kCc8FmEb1nY). Práctica: Prepara los datos y el modelo bigrama.
- `d122` **Let's build GPT, parte 2**. Clase: [Karpathy: Let's build GPT](https://www.youtube.com/watch?v=kCc8FmEb1nY). Práctica: Implementa una cabeza de atención.
- `d123` **Let's build GPT, parte 3**. Clase: [Karpathy: Let's build GPT](https://www.youtube.com/watch?v=kCc8FmEb1nY). Práctica: Agrega varias cabezas y bloques.
- `d124` **Entrena tu GPT**. Clase: [Karpathy: Let's build GPT](https://www.youtube.com/watch?v=kCc8FmEb1nY). Práctica: Usa un texto en español de dominio público.
- `d125` **Modelos de Hugging Face**. Clase: [Hugging Face LLM Course](https://huggingface.co/learn/llm-course). Práctica: Completa el capítulo 1.
- `d126` **Usar Transformers**. Clase: [Hugging Face LLM Course](https://huggingface.co/learn/llm-course). Práctica: Ejecuta un modelo pequeño del capítulo 2.

## Semana 22: Prompts y contexto

- `d127` **Estructura de un prompt**. Clase: [Tutorial interactivo de prompts (Anthropic)](https://github.com/anthropics/prompt-eng-interactive-tutorial). Práctica: Capítulos 1 a 3 con ejercicios.
- `d128` **Roles, datos y formato**. Clase: [Tutorial interactivo de prompts (Anthropic)](https://github.com/anthropics/prompt-eng-interactive-tutorial). Práctica: Capítulos 4 y 5.
- `d129` **Razonamiento y ejemplos**. Clase: [Tutorial interactivo de prompts (Anthropic)](https://github.com/anthropics/prompt-eng-interactive-tutorial). Práctica: Capítulos 6 y 7.
- `d130` **Evitar alucinaciones**. Clase: [Tutorial interactivo de prompts (Anthropic)](https://github.com/anthropics/prompt-eng-interactive-tutorial). Práctica: Capítulos 8 y 9.
- `d131` **Ingeniería de contexto**. Clase: [Context engineering (Anthropic)](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents). Práctica: Resume las 5 ideas principales.
- `d132` **Proyecto corto**. Clase: [Prompt Engineering Guide](https://www.promptingguide.ai/). Práctica: Prueba 3 versiones de un prompt con 20 ejemplos.

## Semana 23: APIs de modelos

- `d133` **Primera llamada**. Clase: [Documentación de la API de Claude](https://platform.claude.com/docs/en/home). Práctica: Envía un mensaje y guarda la clave en .env.
- `d134` **Streaming y conversación**. Clase: [Documentación de la API de Claude](https://platform.claude.com/docs/en/home). Práctica: Haz un chat en la terminal.
- `d135` **Alternativa con nivel gratis**. Clase: [Documentación de Gemini (tiene nivel gratis)](https://aistudio.google.com/docs). Práctica: Repite el chat con otro proveedor.
- `d136` **Salida estructurada**. Clase: [Documentación de Pydantic](https://pydantic.dev/docs/validation/latest/get-started/). Práctica: Valida una respuesta JSON con Pydantic.
- `d137` **Uso de herramientas**. Clase: [Documentación de la API de Claude](https://platform.claude.com/docs/en/home). Práctica: Dale al modelo una calculadora.
- `d138` **Modelos locales**. Clase: [Ollama](https://github.com/ollama/ollama). Práctica: Ejecuta un modelo pequeño en tu PC.

## Semana 24: Proyecto: facturas

- `d139` **Define los campos**. Clase: [Documentación de Pydantic](https://pydantic.dev/docs/validation/latest/get-started/). Práctica: Crea el modelo Pydantic de una factura.
- `d140` **Reúne 20 facturas**. Clase: [Documentación de la API de Claude](https://platform.claude.com/docs/en/home). Práctica: Usa ejemplos ficticios y anota la respuesta correcta.
- `d141` **Extrae los datos**. Clase: [Documentación de la API de Claude](https://platform.claude.com/docs/en/home). Práctica: Procesa las 20 y guarda resultados.
- `d142` **Reintentos y costos**. Clase: [Documentación de la API de Claude](https://platform.claude.com/docs/en/home). Práctica: Registra tokens y costo por factura.
- `d143` **Mide la exactitud**. Clase: [promptfoo](https://www.promptfoo.dev/docs/intro/). Práctica: Calcula aciertos por campo.
- `d144` **Publica el proyecto**. Clase: [promptfoo](https://www.promptfoo.dev/docs/intro/). Práctica: README con resultados y costo.
