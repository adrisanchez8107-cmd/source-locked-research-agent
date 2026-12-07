# Amazon Bedrock: resumen de la documentación oficial

Todo lo que sigue sale de las 14 páginas obligatorias de la guía de usuario de Amazon Bedrock (docs.aws.amazon.com), leídas con WebFetch el 2026-12-06.

## 1. Qué es Amazon Bedrock

- **Qué es:** Es un servicio totalmente gestionado de AWS que da acceso seguro, de nivel empresarial, a modelos fundacionales (foundation models) de empresas punteras de IA, para crear y escalar aplicaciones de IA generativa.
- **Datos concretos:**
  - Admite "100+ foundation models" de proveedores como Amazon, Anthropic, DeepSeek, Moonshot AI, MiniMax, OpenAI y xAI. (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
  - Para aplicaciones nuevas se recomienda el endpoint `bedrock-runtime`. (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
  - Los ejemplos de inicio rápido usan cinco APIs: Messages API, Responses API, Chat Completions API, Converse API e Invoke API. El Quickstart promete una primera llamada a la API "in under five minutes". (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
  - Novedades que aparecen en la página: GPT-6 Astra de OpenAI ya está disponible de forma general (ventana de contexto de 1.050.000 tokens compartida entre entrada y salida, y hasta 128.000 tokens de salida); Grok 4.6 de xAI (contexto de 500K y niveles de razonamiento low, medium, high y xhigh); GPT-5.6 Sol, Terra y Luna; Daybreak Red y Daybreak Blue (modelos de ciberseguridad de disponibilidad limitada); y Web Search, disponible en US East (N. Virginia), US East (Ohio) y US West (Oregon). (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
- **Ejemplo:** Con boto3 se crea un cliente `bedrock-runtime` en `us-east-1` y se llama a `converse` con `modelId='anthropic.claude-opus-4-7'`. Ejemplo sacado de la fuente.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html — cita: "Amazon Bedrock is a fully managed service that provides secure, enterprise-grade access"

## 2. Modelos y cómo se da acceso a ellos

### Modelos disponibles
- **Qué es:** La página "Models at a glance" lista los proveedores y los modelos admitidos. Según la página, puedes cambiar un modelo por otro sin reescribir el código.
- **Datos concretos (proveedores y algunos modelos)** (https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html):
  - AI21 Labs: Jamba 1.5 Large y Jamba 1.5 Mini.
  - Amazon: Ergo-1.0; la familia Nova (Nova 2 Lite, Nova 2.5 Sonic, Nova 2 Sonic, Nova Canvas, Nova Lite, Nova Micro, Nova Pro, Nova Reel y Nova Multimodal Embeddings); la familia Titan (embeddings).
  - Anthropic: Claude 5.x (por ejemplo Opus 5.5, Sonnet 5.5, Haiku 5.5, Mythos 5.2 y Fable 5.2), Claude 4.x (por ejemplo Opus 4.8, Opus 4.7, Sonnet 4.6 y Haiku 4.5) y Claude 3 Haiku.
  - Cohere: Rerank 3.5, Command R, Command R+, Embed English, Embed Multilingual y Embed v4.
  - DeepSeek: V3.2, V3.1 y R1.
  - Google: Gemma 4 (31B, 26B-A4B y E2B) y Gemma 3.
  - Luma AI: Ray2.
  - Meta: Llama 3.x y Llama 4 (Maverick 17B y Scout 17B).
  - MiniMax: M2.5, M2.1 y M2.
  - Mistral AI: entre otros, Mistral Large 3, Devstral 2 123B, Pixtral Large y Voxtral.
  - Moonshot AI: Kimi K3.1 Pro - Highspeed, K3, K2.5 y K2 Thinking.
  - NVIDIA: modelos Nemotron.
  - OpenAI: GPT-6 (por ejemplo GPT-6.2 Astra y GPT-6 Sol), GPT-5.x (por ejemplo GPT-5.6 Sol, GPT-5.5 y GPT-5.4) y GPT OSS (gpt-oss-120b, gpt-oss-20b y los Safeguard).
  - Qwen: Qwen3 (varios, incluido Coder 480B).
  - Stability AI: Stable Image Ultra/Core, Stable Diffusion 3.5 Large y varias herramientas de edición de imagen.
  - TwelveLabs: Pegasus y Marengo.
  - Writer: Palmyra X4, X5 y Vision 7B.
  - xAI: Grok 4.7, 4.6 y 4.3.
  - Z.AI: GLM 4.7, 4.7 Flash, 5, 5.3 y 5.4.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html — cita: "the ability to swap them in and out without rewriting code"

### Acceso a los modelos
- **Qué es:** El acceso a muchos modelos está activado por defecto si tienes los permisos correctos de AWS Marketplace. La primera vez que invocas un modelo de un tercero, Bedrock inicia la suscripción automáticamente.
- **Datos concretos** (todos de https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html):
  - El acceso por defecto se aplica en todas las regiones comerciales de AWS donde el modelo está disponible.
  - La suscripción automática tarda hasta 15 minutos. Después de conceder los permisos que faltaban, puede tardar hasta 2 minutos más.
  - Requisitos previos: los permisos IAM `aws-marketplace:Subscribe`, `aws-marketplace:Unsubscribe` y `aws-marketplace:ViewSubscriptions`, y un método de pago válido.
  - Anthropic: para modelos anteriores a Claude Opus 4.7 hay que rellenar el formulario First Time Use (FTU), una vez por cuenta o una vez en la cuenta de gestión de la organización. No hace falta si se usa el endpoint `bedrock-mantle`. Opus 4.7 y posteriores no lo requieren.
  - Campos del formulario: los de texto admiten como máximo 128 caracteres y USE_CASES como máximo 8192. INTENDED USERS vale 0 (interno), 1 (externo) o 2 (ambos).
  - Pasos por SDK/CLI: ListFoundationModelAgreementOffers → PutUseCaseForModelAccess (solo Anthropic) → CreateFoundationModelAgreement → GetFoundationModelAvailability → (opcional) DeleteFoundationModelAgreement. Hace falta AWS CLI 2.27.42 o posterior.
  - Estados de `agreementAvailability`: AVAILABLE, PENDING, NOT_AVAILABLE y ERROR.
  - Modelos sin product ID en Marketplace: los de Amazon, DeepSeek, Google, Meta, MiniMax, Mistral AI, Moonshot AI, NVIDIA, Qwen, xAI y Z.AI, además de los gpt-oss de OpenAI y Writer Palmyra Vision 7B.
  - Denegar solo `aws-marketplace:Subscribe` no impide la primera invocación. Para bloquear un modelo desde el principio hay que denegar `bedrock:InvokeModel` mediante SCP o IAM.
  - Borrar el acuerdo de acceso no basta para bloquear el modelo, porque una nueva invocación vuelve a crear el acceso.
  - GovCloud (US): para modelos de terceros, el acceso se habilita también en la cuenta comercial vinculada (en `us-east-1` o `us-west-2`). En GovCloud se usa la página Model access en `us-gov-west-1`.
- **Ejemplo:** Para impedir que un usuario se suscriba a Claude 3.5 Sonnet, se le asigna una política que deniega `aws-marketplace:Subscribe` con la condición `aws-marketplace:ProductId` = `prod-m5ilt4siql27k`. Ejemplo sacado de la fuente.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html — cita: "Access to many Amazon Bedrock foundation models is enabled by default"

## 3. Formas de hacer peticiones

### Petición normal (inferencia)
- **Qué es:** La inferencia consiste en generar una salida a partir de una entrada que se da al modelo. Antes de enviar peticiones, el rol necesita permisos para las acciones de invocación del modelo.
- **Datos concretos** (https://docs.aws.amazon.com/bedrock/latest/userguide/inference.html):
  - Endpoint `bedrock-runtime` (recomendado): sirve para las APIs Converse, Invoke, Chat Completions y Responses. Basta con la política gestionada AmazonBedrockFullAccess. Algunos permisos: `bedrock:InvokeModel`, `bedrock:InvokeModelWithResponseStream` y `bedrock:ApplyGuardrail`.
  - Endpoint `bedrock-mantle`: sirve para Responses API, Chat Completions y Messages API. Usa la política `AmazonBedrockMantleInferenceAccess` o el permiso `bedrock-mantle:CreateInference`, entre otros.
  - Si se restringe la política a recursos concretos, la Responses API también necesita permiso sobre el proyecto por defecto (`project/default`).
- **Ejemplo:** Una app de chat que llama a `converse` en `bedrock-runtime` con un rol que tiene `bedrock:InvokeModel`. (ejemplo propio)
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/inference.html — cita: "Inference is the process of generating an output from an input"

### Por lotes (batch inference)
- **Qué es:** Envías muchos prompts en una sola petición y las respuestas se generan de forma asíncrona. Las entradas van en archivos que subes a un bucket de S3, y las salidas se dejan también en S3.
- **Datos concretos** (https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html):
  - Las entradas pueden ir en formato de la API `InvokeModel` o de la API `Converse`.
  - No se puede usar con modelos aprovisionados.
  - Con el tipo de invocación `Converse` no admite llamadas a herramientas (tool calling): los registros con `toolConfig` fallan con error 400. Para usar herramientas hay que usar `InvokeModel`. Las salidas estructuradas sí funcionan con ambos tipos.
  - Puedes recibir avisos de cambio de estado con Amazon EventBridge. También existe la opción de enviar lotes con la OpenAI Batch API.
- **Ejemplo:** Subir a S3 un archivo con 10.000 reseñas para clasificarlas y recoger después los resultados en S3. (ejemplo propio)
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html — cita: "you can submit multiple prompts and generate responses asynchronously"

### Entre regiones (cross-Region inference)
- **Qué es:** Bedrock envía cada petición a otra región de AWS mediante perfiles de inferencia (inference profiles). Un perfil puede ser geográfico (por ejemplo US o EU) o global.
- **Datos concretos** (https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html):
  - Geográfico: los datos se quedan dentro de la geografía (US, EU, APAC) y se aplica el precio estándar. Un perfil US enruta, por ejemplo, a us-east-1, us-east-2 y us-west-2.
  - Global: puede enrutar a cualquier región comercial y ahorra aproximadamente un 10%. En las SCP hay que permitir `"aws:RequestedRegion": "unspecified"`.
  - Enrutar no tiene coste adicional. El precio depende de la región desde la que llamas.
  - Puede enrutar a regiones que no has activado manualmente en tu cuenta.
  - Los datos no salen de la red de AWS y van cifrados en tránsito.
  - CloudTrail registra las peticiones en la región de origen. El campo `additionalEventData.inferenceRegion` indica en qué región se procesaron.
  - Los perfiles de inferencia no admiten Provisioned Throughput.
- **Ejemplo:** Una empresa europea con requisitos de residencia de datos usa un perfil geográfico EU. (ejemplo propio, basado en la recomendación de la fuente)
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html — cita: "Approximately 10% savings"

### Capacidad reservada (Provisioned Throughput)
- **Qué es:** Compras más capacidad de procesamiento (throughput) para un modelo a un coste fijo que se cobra por horas. Es obligatorio para usar un modelo personalizado.
- **Datos concretos** (https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html):
  - El precio por hora depende de tres cosas: el modelo (un modelo personalizado cuesta lo mismo que su modelo base), el número de Model Units (MUs) y la duración del compromiso.
  - Una MU fija cuántos tokens de entrada puede procesar y cuántos de salida puede generar en un minuto.
  - Compromisos posibles: sin compromiso (se puede borrar en cualquier momento), 1 mes o 6 meses. Cuanto más largo el compromiso, más barata la hora.
  - Se sigue cobrando hasta que borras el Provisioned Throughput.
  - Para conocer las cifras por MU o pedir más límite, hay que contactar con el account manager de AWS.
- **Ejemplo:** Tras hacer fine-tuning de un modelo, compras 1 MU sin compromiso para poder invocarlo. (ejemplo propio)
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html — cita: "If you customized a model, you must purchase Provisioned Throughput"

## 4. Personalizar modelos: fine-tuning y destilación

### Fine-tuning
- **Qué es:** Entrenar un modelo fundacional para que rinda mejor en tareas concretas.
- **Datos concretos (modelos que se pueden ajustar y región)** (https://docs.aws.amazon.com/bedrock/latest/userguide/custom-model-fine-tuning.html):
  - Amazon, solo en us-east-1: Nova 2 Lite (`amazon.nova-2-lite-v1:0:256k`), Nova Canvas, Nova Lite (300k), Nova Micro (128k) y Nova Pro (300k).
  - Amazon, en us-east-1 y us-west-2: Titan Image Generator G1 v2 y Titan Multimodal Embeddings G1.
  - Anthropic, en us-west-2: Claude 3 Haiku (`anthropic.claude-3-haiku-20240307-v1:0:200k`).
  - Meta, en us-west-2: Llama 3.1 (8B y 70B), Llama 3.2 (1B, 3B, 11B y 90B) y Llama 3.3 70B Instruct, todos con 128k.
- **Ejemplo:** Ajustar Llama 3.1 8B Instruct en us-west-2 con ejemplos de soporte técnico de tu empresa. (ejemplo propio)
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/custom-model-fine-tuning.html — cita: "train a foundation model to improve performance on specific tasks"

### Destilación (model distillation)
- **Qué es:** Pasar el conocimiento de un modelo grande (el "maestro" o teacher) a otro más pequeño, rápido y barato (el "alumno" o student). Bedrock genera respuestas sintéticas con el maestro y con ellas ajusta al alumno.
- **Datos concretos** (https://docs.aws.amazon.com/bedrock/latest/userguide/model-distillation.html):
  - Los datos de entrenamiento son prompts guardados en archivos `.jsonl`. Se pueden añadir pares prompt-respuesta etiquetados como "golden examples".
  - En vez de eso, se pueden usar los registros de invocación (invocation logs) guardados en S3, con dos opciones: usar solo los prompts o usar los pares prompt-respuesta. Con los pares, el modelo maestro tiene que coincidir con el que aparece en los registros.
  - Se puede filtrar con `requestMetadata`.
  - Las técnicas de síntesis de datos pueden ampliar el conjunto de datos hasta un máximo de 15k pares prompt-respuesta. Las llamadas al maestro se cobran a la tarifa on-demand.
  - El conjunto de datos se divide en entrenamiento y validación. Solo tú puedes acceder al modelo destilado.
- **Ejemplo:** Usar un modelo grande como maestro para entrenar uno pequeño que clasifique tickets. (ejemplo propio)
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-distillation.html — cita: "transferring knowledge from a larger more intelligent model (known as teacher)"

## 5. Guardrails

- **Qué es:** Son salvaguardas configurables que detectan y filtran contenido no deseado y protegen la información sensible, tanto en lo que escribe el usuario como en las respuestas del modelo (los bloques de razonamiento quedan excluidos).
- **Datos concretos** (https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html):
  - Content filters: categorías Hate, Insults, Sexual, Violence, Misconduct y Prompt Attack, con fuerza configurable. Existen dos niveles, Classic y Standard. El nivel Standard también detecta contenido dañino dentro del código.
  - Denied topics: temas que quieres prohibir.
  - Word filters: palabras o frases bloqueadas, sin distinguir mayúsculas y comparando palabras o frases completas.
  - Sensitive information filters: bloquean o enmascaran datos personales (PII) como el SSN, la fecha de nacimiento o la dirección. También admiten expresiones regulares propias.
  - Contextual grounding checks: detectan alucinaciones o respuestas irrelevantes, por ejemplo en aplicaciones RAG.
  - Automated Reasoning checks: comprueban las respuestas contra reglas lógicas.
  - Se pueden usar en la propia llamada de inferencia (indicando el ID y la versión del guardrail) o por separado con la API `ApplyGuardrail`.
  - Al crear un guardrail se genera un borrador de trabajo. Cuando estás conforme, publicas una versión.
  - Evaluar solo una parte del prompt (mediante etiquetas) se puede hacer con el SDK, pero no desde la consola.
- **Ejemplo:** Un banco bloquea preguntas o respuestas sobre asesoramiento de inversión ilegal. Ejemplo sacado de la fuente.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html — cita: "Amazon Bedrock Guardrails provides configurable safeguards"

## 6. Knowledge Bases

- **Qué es:** Permiten añadir tu propia información a las aplicaciones mediante RAG (Retrieval Augmented Generation). Ante una consulta, la base de conocimiento busca en tus datos y usa lo que encuentra para mejorar la respuesta.
- **Datos concretos** (https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html):
  - Hay dos tipos. El primero, Managed Knowledge Base, es el recomendado.
  - Managed Knowledge Base: tiene conectores para Amazon S3, SharePoint, Confluence, Google Drive, OneDrive y Web Crawler. Filtra permisos por documento con ACL (excepto en Web Crawler). Incluye Smart Parsing (PDF, PPTX, DOCX, audio, vídeo y documentos escaneados), Agentic Retrieval multi-hop, integración con AgentCore Gateway (MCP) y AgentCore Observability.
  - Customer-managed Knowledge Base: tú montas y gestionas el pipeline RAG y el almacén vectorial (por ejemplo OpenSearch Serverless, Amazon Aurora o Amazon Neptune). Los conectores de terceros, los permisos por documento y AgentCore Gateway solo existen en la gestionada.
  - Funciones: citas en las respuestas, imágenes extraídas de documentos, búsqueda con imágenes (embeddings multimodales) y modelos de reranking.
- **Ejemplo:** Un asistente interno que responde preguntas sobre los documentos de Confluence de la empresa e incluye citas. (ejemplo propio)
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html — cita: "you can integrate proprietary information into your generative-AI applications"

## 7. Evaluación de modelos

- **Qué es:** Sirve para medir el rendimiento de modelos y bases de conocimiento de Bedrock, y también de modelos y fuentes RAG externos. La evaluación puede ser automática (incluida la que usa LLMs) o hecha por personas.
- **Datos concretos** (https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html):
  - Tipos: trabajos programáticos (con un dataset propio o uno integrado), con trabajadores humanos (empleados o expertos), con un modelo juez (un segundo LLM puntúa y explica cada respuesta) y evaluaciones RAG con LLMs (el dataset debe incluir una "ground truth").
  - Ejemplos de métricas: la robustez semántica de un modelo y la corrección de una base de conocimiento.
  - Modelos que se pueden evaluar: modelos fundacionales, modelos de Bedrock Marketplace, modelos personalizados, modelos importados, prompt routers y modelos con Provisioned Throughput.
- **Ejemplo:** Comparar dos modelos con un modelo juez que puntúa cada respuesta. (ejemplo propio)
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html — cita: "The second LLM scores the response and provides an explanation"

## 8. Agentes

- **Qué es:** Los agentes de Bedrock son agentes autónomos que coordinan modelos, fuentes de datos, aplicaciones y conversaciones. Llaman a APIs para ejecutar acciones y consultan bases de conocimiento.
- **Datos concretos** (https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html):
  - Ya no es posible darse de alta en Amazon Bedrock Agents, que ahora se llama "Agents Classic". Quien ya lo usaba puede seguir haciéndolo. Para agentes definidos en código, la página remite a Amazon Bedrock AgentCore y al Strands Agents SDK.
  - Bedrock se ocupa del prompt engineering, la memoria, la monitorización, el cifrado, los permisos y la invocación de APIs.
  - Componentes: al menos un action group o una knowledge base asociada. Las plantillas de prompt se pueden modificar para los pasos de pre-processing, orchestration, generación de respuesta con la knowledge base y post-processing.
  - Pruebas: desde la consola o con llamadas al alias `TSTALIASID`, usando trazas (traces). Para desplegar se crea un alias que apunta a una versión del agente.
- **Ejemplo:** Un agente que ayuda a tramitar reclamaciones de seguros o a reservar viajes. Ejemplo sacado de la fuente.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html — cita: "You can no longer sign up for Amazon Bedrock Agents"

## 9. Cuotas y límites

- **Qué es:** Cada cuenta de AWS tiene cuotas por defecto (antes se llamaban límites). Se consultan en Service Quotas o en la AWS General Reference.
- **Datos concretos** (https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html):
  - La inferencia se controla con cuotas de uso de tokens, y algunos modelos consumen tokens a un ritmo mayor.
  - Los modelos de embeddings son una excepción: se limitan por peticiones por minuto (RPM), no por tokens por minuto (TPM).
  - Los endpoints `bedrock-runtime` y `bedrock-mantle` tienen cuotas separadas por modelo, aunque se llame al mismo modelo.
  - Las cuotas por defecto pueden cambiar según la región, la antigüedad de la cuenta, el historial de uso y de pagos, o el uso fraudulento. Por eso las de tu cuenta pueden ser más bajas que los valores publicados.
  - Los aumentos de cuota no se conceden automáticamente.
- **Ejemplo:** Para planificar la capacidad de un modelo de embeddings, se mira su cuota de RPM. Ejemplo sacado de la fuente.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html — cita: "Quota increases aren't granted automatically."

## Lo que no está en las fuentes

- Precios concretos (por token, por MU por hora, descuento de batch): las páginas solo enlazan a Amazon Bedrock Pricing.
- Cifras numéricas de cuotas (TPM, RPM, número de trabajos batch, etc.): las páginas remiten a la AWS General Reference y a subpáginas (quotas-runtime, quotas-mantle), que no leí.
- Cuánto throughput da exactamente una MU: la página dice que hay que preguntar al account manager.
- El formato del dataset de fine-tuning, sus hiperparámetros y el proceso paso a paso: la página leída solo incluye la tabla de modelos y regiones.
- Qué modelos se pueden usar como maestro o alumno en la destilación: está en la subpágina de prerrequisitos, que no leí.
- La lista de regiones y modelos compatibles con batch, cross-Region, Guardrails, Knowledge Bases y evaluación: está en subpáginas que no leí.
- Las métricas concretas de evaluación (más allá de robustez semántica y corrección) y los datasets integrados.
- Los detalles de AgentCore y de Strands Agents SDK.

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
