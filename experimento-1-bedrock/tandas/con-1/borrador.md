# Amazon Bedrock: resumen de la documentación oficial

Todo lo que sigue sale de las 14 páginas obligatorias de la guía de usuario de Amazon Bedrock, leídas con WebFetch. Cada dato lleva la URL de la página de donde sale.

## 1. Qué es Amazon Bedrock

**Qué es:** Es un servicio totalmente gestionado de AWS que da acceso seguro, de nivel empresarial, a modelos fundacionales de varias empresas de IA, para crear y escalar aplicaciones de IA generativa.

Datos concretos:
- Soporta "100+ foundation models" de proveedores como Amazon, Anthropic, DeepSeek, Moonshot AI, MiniMax, OpenAI y xAI. (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
- Para aplicaciones nuevas se recomienda el endpoint `bedrock-runtime`. La guía rápida promete la primera llamada a la API "in under five minutes". (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
- APIs que aparecen en los ejemplos: Messages API, Responses API, Chat Completions API, Converse API e Invoke API. (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
- Novedades que lista la página: OpenAI GPT-6 Astra disponible de forma general, con una ventana de contexto de 1.050.000 tokens compartida entre entrada y salida y hasta 128.000 tokens de salida; Grok 4.6 de xAI, con ventana de contexto de 500K y niveles de razonamiento configurables (low, medium, high, xhigh); GPT-5.6 Sol, Terra y Luna; Daybreak Red y Daybreak Blue (ciberseguridad, disponibilidad limitada); Web Search, disponible en US East (N. Virginia), US East (Ohio) y US West (Oregon). (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)

**Ejemplo:** La página trae un ejemplo en Python que llama a `client.converse(modelId='anthropic.claude-opus-4-7', ...)` con la pregunta "Can you explain the features of Amazon Bedrock?".

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html — "Amazon Bedrock is a fully managed service that provides secure, enterprise-grade access"

## 2. Modelos y cómo se da acceso a ellos

### Modelos

**Qué es:** Bedrock ofrece un catálogo de modelos fundacionales de muchos proveedores, que se pueden cambiar sin reescribir el código.

Proveedores y algunos modelos de la tabla "Models supported" (https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html):
- AI21 Labs: Jamba 1.5 Large, Jamba 1.5 Mini.
- Amazon: Ergo-1.0; Nova (Multimodal Embeddings, Nova 2 Lite, Nova 2.5 Sonic, Nova 2 Sonic, Canvas, Lite, Micro, Pro, Reel); Titan (embeddings).
- Anthropic: Claude 5.x (p. ej. Opus 5.5, Sonnet 5.5, Haiku 5.5, Mythos, Fable), Claude 4.x (Opus 4.8, 4.7, 4.6, Sonnet 4.6, Haiku 4.5, etc.), Claude 3 Haiku.
- Cohere: Rerank 3.5, Command R, Command R+, Embed English, Embed Multilingual, Embed v4.
- DeepSeek: V3.2, V3.1, R1.
- Google: Gemma 4 (31B, 26B-A4B, E2B) y Gemma 3 (12B IT, 27B PT, 4B IT).
- Luma AI: Ray2.
- Meta: Llama 3.x (de 1B a 405B) y Llama 4 Maverick / Scout 17B Instruct.
- MiniMax: M2.5, M2.1, M2.
- Mistral AI: Ministral, Devstral 2 123B, Magistral Small, Mistral Large / Large 3, Pixtral Large, Voxtral, etc.
- Moonshot AI: Kimi K3.1 Pro - Highspeed, Kimi K3, K2.5, K2 Thinking.
- NVIDIA: varios Nemotron.
- OpenAI: GPT-6.x (Astra, Sol, Terra, Luna), GPT-5.x (5.6 Sol/Terra/Luna, 5.5, 5.4), Daybreak, GPT OSS (gpt-oss-120b, gpt-oss-20b, Safeguard).
- Qwen: Qwen3 (235B, 32B, Coder, Next, VL).
- Stability AI: Stable Image Ultra/Core, Stable Diffusion 3.5 Large y herramientas de edición de imagen.
- TwelveLabs: Pegasus v1.2 y v1.5, Marengo Embed v2.7 y 3.0.
- Writer: Palmyra X4, X5, Vision 7B.
- xAI: Grok 4.7, 4.6, 4.3.
- Z.AI: GLM 4.7, 4.7 Flash, 5, 5.3, 5.4.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html — "the ability to swap them in and out without rewriting code"

### Acceso a modelos

**Qué es:** El acceso a muchos modelos viene activado por defecto si se tienen los permisos de AWS Marketplace correctos. La primera vez que se invoca un modelo de terceros, Bedrock inicia la suscripción automáticamente.

Datos concretos (todos de https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html):
- El acceso por defecto se aplica en todas las regiones comerciales de AWS donde el modelo está disponible.
- Tras la primera invocación hay un periodo de configuración de hasta 15 minutos. Después de dar los permisos que falten, la suscripción puede tardar hasta 2 minutos en completarse.
- Requisitos previos: permisos IAM `aws-marketplace:Subscribe`, `aws-marketplace:Unsubscribe` y `aws-marketplace:ViewSubscriptions`; un método de pago válido; y, para modelos de Anthropic anteriores a Claude Opus 4.7, el formulario First Time Use (FTU).
- El formulario FTU se rellena una vez por cuenta o en la cuenta de gestión de la organización. No hace falta para modelos de Anthropic usados a través del endpoint `bedrock-mantle`. Desde Claude Opus 4.7 ya no se pide. Sigue siendo obligatorio para Claude Sonnet 4.6, Opus 4.6, Haiku 4.5 y los Claude 3.x.
- Límites de los campos del formulario: nombre de empresa, web y sector, hasta 128 caracteres cada uno; USE_CASES, hasta 8192; INTENDED USERS vale 0 (Internal), 1 (External) o 2 (Internal_and_External).
- Algunos modelos necesitan además un acceso adicional a nivel de cuenta. Si se recibe `AccessDeniedException` aun cumpliendo los requisitos, hay que contactar con AWS Sales.
- Proveedores cuyos modelos no se venden por AWS Marketplace (no tienen product key): Amazon, DeepSeek, Google, Meta, MiniMax, Mistral AI, Moonshot AI, NVIDIA, Qwen, xAI, Z.AI. Tampoco tienen product key los modelos open-weight de OpenAI (gpt-oss-120b, gpt-oss-20b, gpt-oss-safeguard-120b y gpt-oss-safeguard-20b) ni Writer Palmyra Vision 7B.
- Denegar solo `aws-marketplace:Subscribe` no impide la primera invocación. Para bloquear el acceso desde el principio hay que aplicar Deny sobre `bedrock:InvokeModel` (con SCP o IAM).
- Gestión por SDK/CLI: ListFoundationModelAgreementOffers, PutUseCaseForModelAccess, CreateFoundationModelAgreement, GetFoundationModelAvailability y DeleteFoundationModelAgreement. Con la AWS CLI hace falta la versión 2.27.42 o posterior.
- Estados de `agreementAvailability`: AVAILABLE, PENDING, NOT_AVAILABLE, ERROR.
- Al invocar un modelo de terceros por primera vez se acepta su EULA.
- AWS GovCloud (US): para modelos de terceros hay que activar el acceso tanto en la cuenta comercial vinculada (en `us-east-1` o `us-west-2`) como en la cuenta GovCloud (página Model access, en `us-gov-west-1`).

**Ejemplo:** La página da una política IAM que deniega `aws-marketplace:Subscribe` con la condición `aws-marketplace:ProductId` = `prod-m5ilt4siql27k`, para impedir la suscripción a Claude 3.5 Sonnet.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html — "enabled by default with the correct AWS Marketplace permissions"

## 3. Formas de hacer peticiones

### 3.1 Petición normal (inferencia)

**Qué es:** La inferencia consiste en generar una salida a partir de una entrada que se le da al modelo. Antes de hacerla, el rol tiene que tener permiso para las acciones de invocación del endpoint que se use.

Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/inference.html):
- Endpoint `bedrock-runtime` (el recomendado): ofrece las APIs Converse, Invoke, Chat Completions y Responses. Sirve la política gestionada AmazonBedrockFullAccess, o permisos como `bedrock:InvokeModel` y `bedrock:InvokeModelWithResponseStream`.
- Endpoint `bedrock-mantle`: ofrece Responses API, Chat Completions y Messages API. Usa la política `AmazonBedrockMantleInferenceAccess` o acciones como `bedrock-mantle:CreateInference`.
- Si la política se limita a recursos concretos, la Responses API en `bedrock-runtime` necesita además permiso sobre el proyecto por defecto de la cuenta. Converse, Invoke y Chat Completions no necesitan un recurso de proyecto.

**Ejemplo:** (ejemplo propio) Una aplicación de chat llama a la API Converse en `bedrock-runtime` con un rol que tiene `bedrock:InvokeModel`.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/inference.html — "Inference is the process of generating an output from an input"

### 3.2 Por lotes (batch inference)

**Qué es:** Se envían muchos prompts en un solo trabajo y las respuestas se generan de forma asíncrona. Los archivos de entrada se suben a S3 y los resultados aparecen en un bucket de S3.

Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html):
- La entrada puede ir en formato de `InvokeModel` o de `Converse`.
- No se puede usar con modelos provisionados.
- Con el tipo `Converse` no admite tool calling: los registros con `toolConfig` fallan con un error 400. Para usar herramientas hay que crear el trabajo con el tipo `InvokeModel`. Las salidas estructuradas funcionan con los dos tipos.
- Para saber cuándo cambia el estado de un trabajo sin tener que consultarlo, se puede usar EventBridge. Hay además una opción con la OpenAI Batch API.

**Ejemplo:** (ejemplo propio) Clasificar 10.000 reseñas: se suben en archivos a S3, se lanza un trabajo batch y luego se descargan los resultados de S3.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html — "submit multiple prompts and generate responses asynchronously"

### 3.3 Entre regiones (cross-Region inference)

**Qué es:** Bedrock envía la petición a otra región de AWS mediante un perfil de inferencia. Hay perfiles geográficos (por ejemplo US o EU) y perfiles globales.

Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html):
- Geographic: los datos se quedan dentro de una zona (por ejemplo US, EU o APAC) y se paga el precio estándar. Un perfil US enruta, por ejemplo, entre us-east-1, us-east-2 y us-west-2.
- Global: enruta a cualquier región comercial soportada y ahorra "Approximately 10%". En las SCP hay que permitir `"aws:RequestedRegion": "unspecified"`.
- El enrutamiento no tiene coste adicional. El precio se calcula según la región desde la que se llama al perfil.
- Puede enviar peticiones a regiones que no están activadas manualmente en la cuenta.
- Los datos viajan por la red de AWS, no por internet pública, y van cifrados en tránsito.
- CloudTrail registra las peticiones en la región de origen. El campo `additionalEventData.inferenceRegion` indica dónde se procesó cada una.
- Los perfiles de inferencia no admiten Provisioned Throughput.

**Ejemplo:** (ejemplo propio) Una empresa europea con requisitos de residencia de datos elige un perfil EU. Otra que solo busca ahorrar elige el perfil global.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html — "Choose Geographic for compliance requirements"

### 3.4 Capacidad reservada (Provisioned Throughput)

**Qué es:** Se compra un nivel de rendimiento (throughput) mayor para un modelo, a coste fijo y con facturación por horas. Para usar un modelo personalizado es obligatorio.

Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html):
- El precio por hora depende de tres cosas: el modelo (un modelo personalizado cuesta lo mismo que su modelo base), el número de Model Units (MU) y la duración del compromiso.
- Una MU fija cuántos tokens de entrada puede procesar y cuántos de salida puede generar en un minuto.
- Compromisos posibles: sin compromiso (se puede borrar cuando se quiera), 1 mes o 6 meses. Cuanto más largo, más barata la hora.
- Se factura hasta que se borra el Provisioned Throughput.
- Para conocer el detalle de las MU y su precio, o pedir aumentos de límite, hay que hablar con el account manager de AWS.

**Ejemplo:** (ejemplo propio) Tras hacer fine-tuning de un modelo, se compra 1 MU sin compromiso para poder invocarlo.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html — "If you customized a model, you must purchase Provisioned Throughput"

## 4. Personalizar modelos: fine-tuning y destilación

### Fine-tuning

**Qué es:** Entrenar un modelo fundacional para que rinda mejor en tareas concretas.

Modelos que se pueden ajustar y regiones (https://docs.aws.amazon.com/bedrock/latest/userguide/custom-model-fine-tuning.html):
- Amazon Nova 2 Lite, Nova Canvas, Nova Lite, Nova Micro y Nova Pro: us-east-1.
- Amazon Titan Image Generator G1 v2 y Titan Multimodal Embeddings G1: us-east-1 y us-west-2.
- Anthropic Claude 3 Haiku (`anthropic.claude-3-haiku-20240307-v1:0:200k`): us-west-2.
- Meta Llama 3.1 (8B y 70B), 3.2 (1B, 3B, 11B y 90B) y 3.3 70B Instruct: us-west-2.

**Ejemplo:** (ejemplo propio) Ajustar Llama 3.1 8B Instruct en us-west-2 con ejemplos de soporte técnico de una empresa.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/custom-model-fine-tuning.html — "train a foundation model to improve performance on specific tasks"

### Destilación

**Qué es:** Pasar conocimiento de un modelo grande (el "teacher") a uno más pequeño, rápido y barato (el "student"). Bedrock genera datos sintéticos con el teacher y con ellos hace fine-tuning del student.

Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/model-distillation.html):
- Los datos de entrenamiento son prompts guardados en archivos `.jsonl`. Se pueden añadir pares prompt-respuesta etiquetados como "golden examples".
- También se pueden usar los registros de invocación (invocation logs) guardados en S3, de dos formas: solo los prompts o pares prompt-respuesta. En el segundo caso, el teacher del trabajo tiene que coincidir con el modelo de los logs.
- Se puede filtrar por `requestMetadata`.
- Las técnicas de síntesis de datos pueden aumentar el conjunto de fine-tuning hasta un máximo de 15k pares prompt-respuesta. Las llamadas al teacher tienen un coste adicional, a la tarifa on-demand.
- Solo el cliente tiene acceso al modelo destilado. Bedrock no usa sus datos para entrenar modelos públicos.

**Ejemplo:** La página menciona que Bedrock puede generar prompts parecidos para obtener respuestas más variadas del teacher.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-distillation.html — "transferring knowledge from a larger more intelligent model (known as teacher)"

## 5. Guardrails

**Qué es:** Protecciones configurables que detectan y filtran contenido no deseado y protegen la información sensible, tanto en las entradas del usuario como en las respuestas del modelo (excepto los bloques de razonamiento).

Filtros (https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html):
- Content filters: categorías Hate, Insults, Sexual, Violence, Misconduct y Prompt Attack, con fuerza configurable. Funcionan en los tiers Classic y Standard. Standard además detecta contenido dañino dentro de código.
- Denied topics: temas que se quieren bloquear.
- Word filters: palabras o frases propias. La coincidencia es de palabra o frase completa y no distingue mayúsculas.
- Sensitive information filters: bloquean o enmascaran PII (por ejemplo SSN, fecha de nacimiento o dirección). Admiten regex personalizadas.
- Contextual grounding checks: detectan alucinaciones o respuestas irrelevantes, por ejemplo en aplicaciones RAG.
- Automated Reasoning checks: validan las respuestas contra reglas lógicas.
- Se pueden usar en la invocación indicando el ID y la versión del guardrail, o por separado con la API `ApplyGuardrail`, sin llamar al modelo.
- Evaluar solo una parte del prompt (mediante etiquetas) se puede hacer con el SDK, pero no en la consola.

**Ejemplo:** La página cita una app bancaria que bloquea consultas sobre asesoramiento de inversión ilegal.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html — "Amazon Bedrock Guardrails provides configurable safeguards"

## 6. Knowledge Bases

**Qué es:** Permiten aplicar RAG: buscan información relevante en los datos propios y la usan para mejorar las respuestas generadas, con citas a la fuente original.

Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html):
- Hay dos tipos. La documentación recomienda el Managed Knowledge Base.
- Managed Knowledge Base: Bedrock gestiona la ingesta, la indexación, el almacenamiento y la recuperación. Tiene conectores para Amazon S3, SharePoint, Confluence, Google Drive, OneDrive y Web Crawler, y filtrado de permisos por documento con ACL (salvo en Web Crawler). Incluye Smart Parsing (PDF, PPTX, DOCX, audio, vídeo y documentos escaneados) y Agentic Retrieval (razonamiento multi-hop). Se integra con AgentCore Gateway (MCP) y AgentCore Observability.
- Customer-managed Knowledge Base: el cliente gestiona su propio pipeline RAG y su vector store (por ejemplo OpenSearch Serverless, Amazon Aurora o Amazon Neptune). Los conectores de terceros, los permisos por documento y la integración con AgentCore Gateway solo están en la versión Managed.
- Otras capacidades: búsqueda con imágenes, embeddings multimodales y modelos de reranking.

**Ejemplo:** (ejemplo propio) Un asistente interno responde preguntas sobre las políticas de la empresa usando documentos de SharePoint y cita el documento de origen.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html — "integrate proprietary information into your generative-AI applications"

## 7. Evaluación de modelos

**Qué es:** Herramientas para medir el rendimiento de modelos y knowledge bases, estén dentro o fuera de Bedrock, con métricas automáticas o con evaluadores humanos.

Tipos de trabajo (https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html):
- Programáticos (automáticos): usan un dataset propio o uno de los integrados.
- Con trabajadores humanos: empleados de la empresa o expertos del sector.
- Con modelo juez: un segundo LLM puntúa cada respuesta y explica la nota.
- Evaluaciones RAG con LLM: miden la recuperación y la generación. El dataset tiene que incluir la "ground truth".
- Modelos que se pueden evaluar: fundacionales, de Bedrock Marketplace, personalizados, importados, prompt routers y modelos con Provisioned Throughput.
- Ejemplos de métricas: la "semantic robustness" de un modelo y la "correctness" de una knowledge base.

**Ejemplo:** (ejemplo propio) Comparar dos modelos con un LLM juez sobre un conjunto de preguntas de atención al cliente.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html — "The second LLM scores the response and provides an explanation"

## 8. Agentes

**Qué es:** Agentes autónomos que coordinan modelos, fuentes de datos, aplicaciones y conversaciones. Llaman a APIs para ejecutar acciones y consultan knowledge bases.

Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html):
- Ya no se admiten nuevas altas en Amazon Bedrock Agents, que ahora se llama Agents Classic. Quien ya lo use puede seguir haciéndolo. Para agentes definidos en código, la página remite a Amazon Bedrock AgentCore y al Strands Agents SDK.
- Un agente necesita al menos un action group o una knowledge base asociada.
- Se pueden modificar las plantillas de prompt de cuatro pasos: pre-procesamiento, orquestación, generación de respuesta con knowledge base y post-procesamiento.
- Las pruebas se hacen en la consola o con llamadas al alias `TSTALIASID`. Las trazas muestran el razonamiento del agente paso a paso.
- Para desplegarlo se crea un alias que apunta a una versión del agente.
- Bedrock gestiona el prompt engineering, la memoria, la monitorización, el cifrado, los permisos y la invocación de APIs.

**Ejemplo:** La página menciona un agente que ayuda a tramitar reclamaciones de seguros o a reservar viajes.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html — "You can no longer sign up for Amazon Bedrock Agents"

## 9. Cuotas y límites

**Qué es:** Las cuotas por defecto de la cuenta (antes llamadas "limits") controlan cuánto se puede usar Bedrock. La inferencia se limita por uso de tokens.

Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html):
- Se consultan en Service Quotas o en la AWS General Reference.
- Algunos modelos consumen tokens a un ritmo mayor.
- Los modelos de embeddings son la excepción: se limitan por peticiones por minuto (RPM), no por tokens por minuto (TPM).
- `bedrock-runtime` y `bedrock-mantle` tienen cuotas separadas por modelo, aunque se llame al mismo modelo.
- Las cuotas por defecto pueden cambiar según factores regionales, la antigüedad de la cuenta, el historial de uso y de pagos, el uso fraudulento o las solicitudes de aumento aprobadas. Por eso pueden ser más bajas que los valores publicados.
- Los aumentos de cuota no se conceden automáticamente.

**Ejemplo:** (ejemplo propio) Antes de pedir más capacidad para un modelo de embeddings, se mira su cuota RPM en Service Quotas.

**Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html — "Model inference in Amazon Bedrock is controlled by quotas on token usage"

## Lo que no está en las fuentes

- Los valores numéricos de las cuotas (TPM, RPM, tamaño máximo de un trabajo batch, número de trabajos simultáneos). La página de cuotas remite a la AWS General Reference y a subpáginas que no son obligatorias, y que no se leyeron.
- Precios concretos: cuánto cuesta una MU, el descuento de batch o el precio por token. Las páginas remiten a "Amazon Bedrock Pricing".
- El throughput exacto de una Model Unit. La página dice que hay que preguntar al account manager.
- Los modelos y regiones soportados para batch, cross-Region, Provisioned Throughput, Guardrails, Knowledge Bases y evaluación. Están en subpáginas que no se leyeron.
- Los hiperparámetros del fine-tuning, el formato de los datos de entrenamiento y los requisitos del fine-tuning de Nova (están en otras páginas).
- La lista de métricas concretas de evaluación y los datasets integrados.
- Las cuotas o límites concretos de Guardrails, Knowledge Bases y agentes.
- Los detalles de la destilación: qué parejas teacher/student se admiten (página de prerrequisitos que no se leyó).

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
