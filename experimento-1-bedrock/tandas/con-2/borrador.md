# Amazon Bedrock: resumen de las páginas obligatorias

Todo lo que sigue sale de las 14 páginas obligatorias de la guía de usuario de Amazon Bedrock (docs.aws.amazon.com), leídas con WebFetch. Al lado de cada dato va la URL de la que sale.

---

## 1. Qué es Amazon Bedrock

**Qué es:** Es un servicio totalmente gestionado de AWS que da acceso seguro, de nivel empresarial, a modelos fundacionales de varias empresas de IA. Sirve para construir y escalar aplicaciones de IA generativa.

**Datos concretos:**
- Admite "100+ foundation models" de proveedores como Amazon, Anthropic, DeepSeek, Moonshot AI, MiniMax, OpenAI y xAI. (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
- Para aplicaciones nuevas recomienda el endpoint `bedrock-runtime`. (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
- La guía rápida promete la primera llamada a la API "in under five minutes". (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
- Los ejemplos de código muestran cinco APIs: Messages API, Responses API, Chat Completions API, Converse API e Invoke API. (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
- Novedades que lista la página:
  - OpenAI GPT-6 Astra: ventana de contexto de 1.050.000 tokens, compartida entre entrada y salida, con hasta 128.000 tokens de salida.
  - xAI Grok 4.6: ventana de contexto de 500K y niveles de razonamiento low, medium, high y xhigh.
  - OpenAI GPT-5.6 Sol, Terra y Luna: disponibles en `bedrock-runtime` y con inferencia entre regiones Global y Geo.
  - Daybreak Red y Daybreak Blue: modelos de ciberseguridad de OpenAI, con disponibilidad limitada.
  - Web Search: disponible en US East (N. Virginia), US East (Ohio) y US West (Oregon).

  (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
- Opciones de personalización que menciona: fine-tuning, continued pre-training y destilación. (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)

**Ejemplo:** La página trae código Python que usa `boto3.client('bedrock-runtime', region_name='us-east-1')` y `client.converse(modelId='anthropic.claude-opus-4-7', ...)` para preguntarle a un modelo por las funciones de Bedrock.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html. Cita: "Amazon Bedrock is a fully managed service that provides secure, enterprise-grade access"

---

## 2. Modelos y cómo se da acceso a ellos

### 2.1 Catálogo de modelos

**Qué es:** Bedrock da acceso a muchos modelos fundacionales y permite cambiar de uno a otro sin reescribir código.

**Datos concretos** (todos de https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html):
- Proveedores que aparecen en la tabla: AI21 Labs, Amazon, Anthropic, Cohere, DeepSeek, Google, Luma AI, Meta, MiniMax, Mistral AI, Moonshot AI, NVIDIA, OpenAI, Qwen, Stability AI, TwelveLabs, Writer, xAI y Z.AI.
- Algunos modelos por proveedor:
  - **AI21 Labs:** Jamba 1.5 Large y Mini.
  - **Amazon:** Ergo-1.0; Nova (2 Lite, 2.5 Sonic, 2 Sonic, Canvas, Lite, Micro, Pro, Reel, Multimodal Embeddings); Titan Embeddings.
  - **Anthropic:**
    - Claude 5.x: Fable, Mythos, Haiku 5.5, Sonnet 5.5, Opus 5.5, etc.
    - Claude 4.x: Opus 4.8, Opus 4.7, Opus 4.6, Sonnet 4.6, Haiku 4.5, etc.
    - Claude 3 Haiku.
  - **Cohere:** Rerank 3.5, Command R/R+, Embed.
  - **DeepSeek:** V3.2, V3.1, R1.
  - **Google:** Gemma 4 y Gemma 3.
  - **Luma AI:** Ray2.
  - **Meta:** Llama 3.x y Llama 4 Maverick/Scout 17B.
  - **MiniMax:** M2.5, M2.1, M2.
  - **Mistral AI:** varios modelos, entre ellos Mistral Large 3, Pixtral Large y Voxtral.
  - **Moonshot AI:** Kimi K3.1 Pro - Highspeed, K3, K2.5, K2 Thinking.
  - **NVIDIA:** Nemotron.
  - **OpenAI:** GPT-6.x, GPT-5.x y GPT OSS (gpt-oss-120b, gpt-oss-20b y versiones Safeguard).
  - **Qwen:** Qwen3.
  - **Stability AI:** Stable Image y Stable Diffusion 3.5 Large.
  - **TwelveLabs:** Pegasus y Marengo.
  - **Writer:** Palmyra X4, X5 y Vision 7B.
  - **xAI:** Grok 4.7, 4.6 y 4.3.
  - **Z.AI:** GLM 4.7, GLM 5, 5.3 y 5.4.

**Ejemplo:** Una aplicación que hoy usa Llama 3.3 70B Instruct puede pasar a otro modelo del catálogo sin reescribir el código (ejemplo propio basado en la frase de la fuente).

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html. Cita: "the ability to swap them in and out without rewriting code"

### 2.2 Acceso a los modelos

**Qué es:** Muchos modelos vienen activados por defecto si la cuenta tiene los permisos de AWS Marketplace adecuados. La primera vez que se invoca un modelo de terceros, Bedrock inicia la suscripción automáticamente.

**Datos concretos** (todos de https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html):
- El acceso por defecto aplica en todas las regiones comerciales de AWS donde el modelo está disponible.
- La suscripción automática tarda "up to 15 minutes". Si faltaban permisos y luego se conceden, la suscripción puede tardar hasta 2 minutos más en completarse. Mientras tanto la API puede devolver `AccessDeniedException`.
- Requisitos previos:
  - Permisos IAM `aws-marketplace:Subscribe`, `aws-marketplace:Unsubscribe` y `aws-marketplace:ViewSubscriptions`.
  - Un método de pago válido.
  - Para modelos de Anthropic anteriores a Claude Opus 4.7, el formulario First Time Use (FTU).
- El formulario FTU:
  - Se envía una vez por cuenta, o una vez en la cuenta de administración de la organización. Las demás cuentas de la organización lo heredan.
  - No se pide para modelos de Anthropic usados a través del endpoint `bedrock-mantle`.
  - Desde Claude Opus 4.7 ya no hace falta. Sigue siendo obligatorio para Claude Sonnet 4.6, Opus 4.6, Haiku 4.5 y los Claude 3.x.
  - Límites de los campos: nombre de empresa, web e industria con máximo 128 caracteres; casos de uso con máximo 8192.
  - INTENDED USERS admite 0 (interno), 1 (externo) o 2 (ambos).
- Hay modelos que necesitan además un acceso adicional a nivel de cuenta. Si se cumplen los requisitos y aun así sale `AccessDeniedException`, hay que contactar con AWS Sales.
- La condición `aws-marketplace:ProductId` sirve para limitar qué modelos se pueden suscribir.
- Proveedores cuyos modelos no se venden en AWS Marketplace y no tienen product key: Amazon, DeepSeek, Google, Meta, MiniMax, Mistral AI, Moonshot AI, NVIDIA, Qwen, xAI y Z.AI.
- Modelos sin product key aunque otros modelos de su proveedor sí lo tengan: los open-weight de OpenAI (gpt-oss-120b, gpt-oss-20b, gpt-oss-safeguard-120b y gpt-oss-safeguard-20b) y Writer Palmyra Vision 7B.
- Denegar solo `aws-marketplace:Subscribe` no bloquea la primera invocación. Para bloquear el acceso desde el principio hay que denegar `bedrock:InvokeModel` con una SCP o con IAM.
- Gestión por SDK/CLI:
  - Requiere AWS CLI 2.27.42 o posterior.
  - APIs: ListFoundationModelAgreementOffers, PutUseCaseForModelAccess, CreateFoundationModelAgreement, GetFoundationModelAvailability y DeleteFoundationModelAgreement.
  - Los estados posibles son `AVAILABLE`, `PENDING`, `NOT_AVAILABLE` y `ERROR`.
- AWS GovCloud (US):
  - Para modelos de terceros, el acceso se activa en la cuenta comercial vinculada (en `us-east-1` o `us-west-2`) y también en la cuenta GovCloud.
  - En GovCloud se usa la página "Model access" de la región `us-gov-west-1`.

**Ejemplo:** La página incluye una política IAM que deniega `aws-marketplace:Subscribe` para el product ID `prod-m5ilt4siql27k` (Claude 3.5 Sonnet). Así se impide que una identidad pida acceso a ese modelo.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html. Cita: "Access to many Amazon Bedrock foundation models is enabled by default"

---

## 3. Formas de hacer peticiones

### 3.1 Petición normal (inferencia)

**Qué es:** La inferencia es generar una salida a partir de una entrada que se da al modelo. Antes de enviar peticiones, el rol necesita permisos para las acciones de invocación del endpoint que se use.

**Datos concretos** (todos de https://docs.aws.amazon.com/bedrock/latest/userguide/inference.html):
- Endpoint recomendado: `bedrock-runtime`, con las APIs Converse, Invoke, Chat Completions y Responses. La política gestionada AmazonBedrockFullAccess es suficiente.
- Endpoint `bedrock-mantle`: APIs Responses, Chat Completions y Messages. La política gestionada es `AmazonBedrockMantleInferenceAccess`.
- Algunas acciones IAM: `bedrock:InvokeModel`, `bedrock:InvokeModelWithResponseStream`, `bedrock:ApplyGuardrail` y `bedrock-mantle:CreateInference`.
- Si la política se limita a recursos concretos, la Responses API en `bedrock-runtime` necesita también permiso sobre el proyecto por defecto de la cuenta (`project/default`).
- Temas relacionados: parámetros de inferencia, salidas JSON validadas, razonamiento del modelo e inferencia optimizada para latencia.

**Ejemplo:** Una llamada `invoke_model` con `modelId='anthropic.claude-opus-4-7'` y `max_tokens: 1024`, como la del código de ejemplo de https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/inference.html. Cita: "Inference is the process of generating an output from an input"

### 3.2 Inferencia por lotes (batch)

**Qué es:** Se envían muchos prompts en una sola petición y las respuestas se generan de forma asíncrona. Las entradas se suben en archivos a un bucket de S3 y los resultados se dejan también en S3.

**Datos concretos** (todos de https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html):
- Las entradas pueden ir en formato de la API `InvokeModel` o de la API `Converse`.
- No está disponible para modelos aprovisionados (provisioned).
- Con el tipo `Converse` no admite llamadas a herramientas (tool calling): los registros con `toolConfig` fallan con un error 400. Para usar herramientas hay que crear el trabajo con el tipo `InvokeModel`.
- Las salidas estructuradas sí funcionan con los dos tipos.
- Se puede usar Amazon EventBridge para recibir avisos cuando cambia el estado de un trabajo.
- Hay una opción para enviar lotes con la OpenAI Batch API.

**Ejemplo:** Subir a S3 un archivo con miles de prompts para clasificar reseñas, lanzar un trabajo batch y recoger después los resultados en S3 (ejemplo propio).

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html. Cita: "submit multiple prompts and generate responses asynchronously"

### 3.3 Inferencia entre regiones (cross-Region)

**Qué es:** Las peticiones se reparten entre varias regiones de AWS mediante perfiles de inferencia (inference profiles). Hay perfiles geográficos (US, EU, APAC) y perfiles globales.

**Datos concretos** (todos de https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html):
- **Geográfico:** los datos se quedan dentro de la geografía. Por ejemplo, un perfil US enruta a us-east-1, us-east-2 y us-west-2. Tiene el precio estándar.
- **Global:** enruta a cualquier región comercial admitida. Tiene "Approximately 10% savings" de coste.
- Requisitos de SCP: con el geográfico hay que permitir todas las regiones de destino; con el global hay que permitir `"aws:RequestedRegion": "unspecified"`.
- No hay coste adicional por el enrutamiento. El precio se calcula según la región desde la que se llama.
- Puede enviar peticiones a regiones que no se han activado manualmente en la cuenta.
- Los datos viajan por la red de AWS, no por internet público, y van cifrados en tránsito.
- CloudTrail registra las peticiones en la región de origen. El campo `additionalEventData.inferenceRegion` indica dónde se procesó cada una.
- Los perfiles de inferencia no admiten Provisioned Throughput.

**Ejemplo:** Una empresa con requisitos de residencia de datos en la UE usa un perfil geográfico EU. Otra que solo busca ahorrar usa el perfil global (ejemplo propio basado en la tabla de la fuente).

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html. Cita: "Choose Global cross-Region inference when you want cost savings"

### 3.4 Capacidad reservada (Provisioned Throughput)

**Qué es:** Se compra un nivel de rendimiento (throughput) más alto para un modelo a un coste fijo, y se factura por horas. Para usar un modelo personalizado es obligatorio comprar Provisioned Throughput.

**Datos concretos** (todos de https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html):
- El precio por hora depende de tres cosas:
  1. El modelo. Un modelo personalizado cuesta lo mismo que su modelo base.
  2. El número de Model Units (MU). Cada MU fija cuántos tokens de entrada procesa y cuántos de salida genera por minuto.
  3. El compromiso de permanencia.
- Opciones de compromiso:
  - Sin compromiso: se puede borrar en cualquier momento.
  - 1 mes.
  - 6 meses.

  Cuanto más largo es el compromiso, más barata sale la hora.
- La facturación sigue hasta que se borra el Provisioned Throughput.
- Para conocer el detalle de una MU, su precio o pedir más límite, hay que hablar con el account manager de AWS.

**Ejemplo:** Comprar 1 MU con compromiso de 6 meses para un modelo personalizado y no poder borrarlo hasta que pasen esos 6 meses (ejemplo propio basado en la fuente).

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html. Cita: "If you customized a model, you must purchase Provisioned Throughput"

---

## 4. Personalizar modelos: fine-tuning y destilación

### 4.1 Fine-tuning

**Qué es:** Entrenar un modelo fundacional para que rinda mejor en tareas concretas.

**Datos concretos.** Modelos que se pueden ajustar y su región (fuente: https://docs.aws.amazon.com/bedrock/latest/userguide/custom-model-fine-tuning.html):

| Modelo | Model ID | Región |
| --- | --- | --- |
| Amazon Nova 2 Lite | `amazon.nova-2-lite-v1:0:256k` | us-east-1 |
| Amazon Nova Canvas | `amazon.nova-canvas-v1:0` | us-east-1 |
| Amazon Nova Lite | `amazon.nova-lite-v1:0:300k` | us-east-1 |
| Amazon Nova Micro | `amazon.nova-micro-v1:0:128k` | us-east-1 |
| Amazon Nova Pro | `amazon.nova-pro-v1:0:300k` | us-east-1 |
| Amazon Titan Image Generator G1 v2 | `amazon.titan-image-generator-v2:0` | us-east-1, us-west-2 |
| Amazon Titan Multimodal Embeddings G1 | `amazon.titan-embed-image-v1:0` | us-east-1, us-west-2 |
| Anthropic Claude 3 Haiku | `anthropic.claude-3-haiku-20240307-v1:0:200k` | us-west-2 |
| Meta Llama 3.1 70B Instruct | `meta.llama3-1-70b-instruct-v1:0:128k` | us-west-2 |
| Meta Llama 3.1 8B Instruct | `meta.llama3-1-8b-instruct-v1:0:128k` | us-west-2 |
| Meta Llama 3.2 1B Instruct | `meta.llama3-2-1b-instruct-v1:0:128k` | us-west-2 |
| Meta Llama 3.2 3B Instruct | `meta.llama3-2-3b-instruct-v1:0:128k` | us-west-2 |
| Meta Llama 3.2 11B Instruct | `meta.llama3-2-11b-instruct-v1:0:128k` | us-west-2 |
| Meta Llama 3.2 90B Instruct | `meta.llama3-2-90b-instruct-v1:0:128k` | us-west-2 |
| Meta Llama 3.3 70B Instruct | `meta.llama3-3-70b-instruct-v1:0:128k` | us-west-2 |

**Ejemplo:** Ajustar Claude 3 Haiku en us-west-2 para que responda con el estilo de soporte de una empresa (ejemplo propio).

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/custom-model-fine-tuning.html. Cita: "train a foundation model to improve performance on specific tasks"

### 4.2 Destilación (Model Distillation)

**Qué es:** Pasar conocimiento de un modelo grande (el "teacher", o profesor) a uno más pequeño, rápido y barato (el "student", o alumno). Bedrock genera datos sintéticos con el profesor y con ellos ajusta al alumno.

**Datos concretos** (todos de https://docs.aws.amazon.com/bedrock/latest/userguide/model-distillation.html):
- Los datos de entrenamiento son prompts guardados en archivos `.jsonl`.
- Hay dos maneras de preparar los datos:
  - Dar prompts propios, opcionalmente con pares prompt-respuesta etiquetados que sirven de "golden examples".
  - Usar los registros de invocación (invocation logs) de CloudWatch Logs guardados en S3. En ese caso se pueden usar solo los prompts o los pares prompt-respuesta.
- Si se usan pares de los registros, el modelo profesor del trabajo tiene que ser el mismo que aparece en los registros. Se puede filtrar por `requestMetadata`.
- Las técnicas de síntesis pueden ampliar el conjunto de datos hasta un máximo de 15k pares prompt-respuesta.
- Las llamadas al profesor tienen coste extra, a la tarifa on-demand de ese modelo.
- Los datos se dividen en entrenamiento y validación. Solo los de entrenamiento se usan para ajustar al alumno.
- Solo el cliente accede al modelo destilado. Bedrock no usa sus datos para entrenar otros modelos públicos.

**Ejemplo:** Usar los registros de invocación de un modelo grande en producción para crear una versión pequeña y barata para el mismo caso de uso (ejemplo propio basado en la opción "production data" de la fuente).

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-distillation.html. Cita: "transferring knowledge from a larger more intelligent model (known as teacher)"

---

## 5. Guardrails

**Qué es:** Son salvaguardas configurables que detectan y filtran contenido no deseado y protegen información sensible, tanto en las entradas del usuario como en las respuestas del modelo. No se aplican a los bloques de razonamiento.

**Datos concretos.** Tipos de filtro (fuente: https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html):
- **Content filters:** categorías Hate, Insults, Sexual, Violence, Misconduct y Prompt Attack, con una intensidad configurable para cada una. Funcionan con texto e imagen. Existen en los niveles Classic y Standard. El nivel Standard también revisa código: comentarios, nombres de variables y funciones, y cadenas de texto.
- **Denied topics:** temas prohibidos que define el usuario.
- **Word filters:** palabras o frases que se quieren bloquear. La coincidencia ignora mayúsculas y minúsculas y busca la palabra o frase completa. Hay una opción lista para usar contra palabrotas.
- **Sensitive information filters:** bloquean o enmascaran datos personales (PII) como el SSN, la fecha de nacimiento o la dirección. También admiten expresiones regulares propias.
- **Contextual grounding checks:** detectan alucinaciones o respuestas que no responden a la pregunta, por ejemplo en aplicaciones RAG.
- **Automated Reasoning checks:** validan las respuestas contra un conjunto de reglas lógicas.

Otros datos de la misma página (https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html):
- Al crear un guardrail hay un borrador de trabajo que se puede ir modificando. Cuando está listo, se crea una versión.
- Se usa indicando el ID y la versión en la llamada de inferencia, o con la API `ApplyGuardrail` sin invocar ningún modelo.
- Evaluar solo una parte del prompt mediante etiquetas se puede hacer con el AWS SDK, pero no desde la consola.

**Ejemplo:** La fuente da tres:
- Un chatbot que filtra entradas dañinas.
- Un banco que bloquea consejos de inversión ilegales.
- Un call center que oculta datos personales en las transcripciones.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html. Cita: "Amazon Bedrock Guardrails provides configurable safeguards"

---

## 6. Knowledge Bases

**Qué es:** Permiten meter información propia en aplicaciones de IA generativa mediante RAG (Retrieval Augmented Generation). Ante una consulta, la base de conocimiento busca en los datos y la información encontrada se usa para mejorar la respuesta.

**Datos concretos** (todos de https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html):
- Hay dos tipos de base de conocimiento.
- **Managed Knowledge Base** (la recomendada):
  - Bedrock gestiona la ingesta, la indexación, el almacenamiento y la recuperación.
  - Conectores: Amazon S3, SharePoint, Confluence, Google Drive, OneDrive y Web Crawler.
  - Permisos por documento mediante ACL, salvo en Web Crawler.
  - Smart Parsing para PDF, PPTX, DOCX, audio, vídeo y documentos escaneados.
  - Agentic Retrieval para razonamiento multi-hop.
  - Integración con AgentCore Gateway (MCP) y con AgentCore Observability.
- **Customer-managed Knowledge Base:**
  - El cliente monta su propio pipeline RAG con su vector store, por ejemplo OpenSearch Serverless, Amazon Aurora o Amazon Neptune.
  - No tiene conectores de terceros, permisos por documento ni la integración nativa con AgentCore Gateway.
- Qué se puede hacer:
  - Responder consultas.
  - Generar respuestas con citas.
  - Ampliar prompts con la información recuperada.
  - Recuperar imágenes de los documentos.
  - Buscar usando imágenes como consulta, con embeddings multimodales.
  - Usar modelos de reranking.
- Otras opciones del índice: bases sobre datos estructurados, sobre un índice Amazon Kendra GenAI y sobre grafos de Amazon Neptune Analytics.

**Ejemplo:** Conectar la carpeta SharePoint de RR. HH. a una Managed Knowledge Base para que un asistente conteste preguntas sobre vacaciones con citas al documento original (ejemplo propio).

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html. Cita: "you can integrate proprietary information into your generative-AI applications"

---

## 7. Evaluación de modelos

**Qué es:** Sirve para medir el rendimiento de modelos y bases de conocimiento, tanto de Bedrock como de fuera. Las evaluaciones pueden ser automáticas (con métricas calculadas, también usando LLMs) o humanas.

**Datos concretos.** Tipos de trabajo (fuente: https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html):
- **Programáticos (automáticos):** con un dataset propio o con uno incorporado.
- **Con trabajadores humanos:** empleados de la empresa o expertos del sector.
- **Con modelo juez:** un segundo LLM puntúa cada respuesta y explica la puntuación.
- **Evaluaciones RAG con LLM:** miden si se recupera información relevante y se generan respuestas útiles. Requieren un dataset con la "ground truth".

Otros datos de la misma página (https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html):
- Ejemplos de métricas: la robustez semántica de un modelo y la corrección de una base de conocimiento.
- Modelos que se pueden evaluar:
  - Modelos fundacionales.
  - Modelos de Bedrock Marketplace.
  - Modelos personalizados.
  - Modelos importados.
  - Prompt routers.
  - Modelos con Provisioned Throughput.

**Ejemplo:** Comparar dos modelos para resumir textos, usando un LLM juez que puntúa y justifica cada resumen (ejemplo propio).

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html. Cita: "The second LLM scores the response and provides an explanation"

---

## 8. Agentes

**Qué es:** Amazon Bedrock Agents permite crear agentes autónomos que coordinan modelos, fuentes de datos, aplicaciones y conversaciones. Llaman a APIs para ejecutar acciones y consultan bases de conocimiento.

**Datos concretos** (todos de https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html):
- **Aviso importante:** ya no es posible darse de alta en Amazon Bedrock Agents, que ahora se llama "Agents Classic". Quien ya lo usa puede seguir haciéndolo. Para agentes definidos por código, la página remite a Amazon Bedrock AgentCore y al Strands Agents SDK.
- Bedrock se encarga de la ingeniería de prompts, la memoria, la monitorización, el cifrado, los permisos y la invocación de APIs.
- Qué hacen los agentes:
  - Dividen las tareas en pasos.
  - Piden más datos al usuario conversando con él.
  - Llaman a APIs de los sistemas de la empresa.
  - Consultan fuentes de datos.
- Pasos para usar un agente:
  1. (Opcional) Crear una base de conocimiento.
  2. Configurar el agente con al menos un action group o una base de conocimiento asociada.
  3. (Opcional) Ajustar las plantillas de prompt de pre-processing, orchestration, respuesta de la base de conocimiento y post-processing.
  4. Probarlo en la consola o con llamadas a `TSTALIASID`, usando trazas.
  5. Crear un alias que apunte a una versión.
  6. Hacer que la aplicación llame al alias.
  7. Iterar con nuevas versiones y alias.

**Ejemplo:** La fuente pone dos: un agente que ayuda a tramitar reclamaciones de seguros y otro que ayuda a hacer reservas de viaje.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html. Cita: "You can no longer sign up for Amazon Bedrock Agents"

---

## 9. Cuotas y límites

**Qué es:** Cada cuenta de AWS tiene cuotas por defecto (antes llamadas límites) en Bedrock. La inferencia se controla con cuotas de uso de tokens.

**Datos concretos** (todos de https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html):
- Las cuotas se consultan en Service Quotas, eligiendo "Amazon Bedrock", o en la AWS General Reference.
- Algunos modelos consumen tokens a mayor ritmo que otros.
- Los modelos de embeddings son una excepción: se limitan por peticiones por minuto (RPM) en lugar de por tokens por minuto (TPM).
- Los endpoints `bedrock-runtime` y `bedrock-mantle` tienen cuotas separadas para cada modelo, aunque se llame al mismo modelo por los dos.
- Las cuotas por defecto pueden cambiar según la región, la antigüedad de la cuenta, el historial de uso y de pagos, el uso fraudulento o la aprobación de una solicitud de aumento. Por eso pueden ser más bajas que los valores publicados.
- Los aumentos de cuota "aren't granted automatically".

Otros límites que aparecen en otras páginas:
- Provisioned Throughput: para pedir más límite de MU hay que contactar con el account manager. (https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html)
- Las cuotas de batch inference están en la AWS General Reference. (https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html)

**Ejemplo:** Para planificar capacidad con un modelo de embeddings hay que mirar su cuota de RPM, no la de TPM.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html. Cita: "Model inference in Amazon Bedrock is controlled by quotas on token usage"

---

## Lo que no está en las fuentes

- **Cifras de cuotas:** ninguna página obligatoria da valores numéricos concretos (TPM, RPM, número de trabajos batch, etc.). Remiten a la AWS General Reference y a subpáginas (quotas-runtime, quotas-mantle, quotas-increase) que no se leyeron.
- **Precios concretos:** no aparecen precios por token, por MU ni de batch inference. Solo se remite a la página de precios de Bedrock. El único dato de coste es el ahorro aproximado del 10% de la inferencia global entre regiones.
- **Descuento de batch:** no se dice cuánto más barata es la inferencia por lotes ni qué modelos o regiones la admiten. Eso está en subpáginas no leídas.
- **Fine-tuning:** la página no explica el formato de los datos de entrenamiento, los pasos del trabajo ni los hiperparámetros. Remite a "Custom model hyperparameters" y a la documentación de Amazon Nova.
- **Destilación:** no se dice qué parejas de profesor y alumno se admiten. Remite a "Prerequisites for model distillation".
- **Guardrails:** no aparecen los idiomas admitidos, las regiones, los límites (número de temas o de palabras) ni los precios.
- **Knowledge Bases:** no aparecen límites de tamaño, de número de documentos ni la lista completa de vector stores.
- **Evaluación:** no hay una lista completa de métricas ni de datasets incorporados.
- **Agentes:** no se detallan las diferencias técnicas entre Agents Classic y AgentCore.

## Fuentes consultadas

1. https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html
2. https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html
3. https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html
4. https://docs.aws.amazon.com/bedrock/latest/userguide/inference.html
5. https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html
6. https://docs.aws.amazon.com/bedrock/latest/userguide/custom-model-fine-tuning.html
7. https://docs.aws.amazon.com/bedrock/latest/userguide/model-distillation.html
8. https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html
9. https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html
10. https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html
11. https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html
12. https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html
13. https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html
14. https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html
