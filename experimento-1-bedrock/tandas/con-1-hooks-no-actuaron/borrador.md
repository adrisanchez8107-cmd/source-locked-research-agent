# Amazon Bedrock: resumen de las páginas obligatorias

## 1. Qué es Amazon Bedrock

- **Qué es:** Es un servicio de AWS totalmente gestionado que da acceso seguro, de nivel empresarial, a modelos fundacionales (foundation models) de varias empresas de IA. Sirve para crear y escalar aplicaciones de IA generativa.
- **Datos concretos:**
  - Admite "100+ foundation models" de proveedores como Amazon, Anthropic, DeepSeek, Moonshot AI, MiniMax, OpenAI y xAI. (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
  - La página dice que con el Quickstart se puede hacer la primera llamada a la API "in under five minutes" y recomienda el endpoint `bedrock-runtime` para aplicaciones nuevas. (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
  - Los ejemplos de código muestran cinco APIs: Messages API, Responses API, Chat Completions API, Converse API e Invoke API. (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
  - Novedades que cita la página: GPT-6 Astra de OpenAI ya está disponible de forma general, con una ventana de contexto de 1.050.000 tokens (compartida entre entrada y salida) y hasta 128.000 tokens de salida. Grok 4.6 de xAI tiene una ventana de contexto de 500K y niveles de razonamiento configurables (low, medium, high, xhigh). Web Search está disponible en US East (N. Virginia), US East (Ohio) y US West (Oregon). Los modelos GPT-5.6 Sol, Terra y Luna funcionan con cross-Region inference Global y Geo. Daybreak Red y Daybreak Blue son modelos de ciberseguridad con disponibilidad limitada. (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
- **Ejemplo:** El ejemplo de la Converse API crea un cliente `boto3.client('bedrock-runtime', region_name='us-east-1')` y llama a `converse` con el modelo `anthropic.claude-opus-4-7`. (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html — "Amazon Bedrock is a fully managed service that provides secure, enterprise-grade access"

## 2. Modelos y cómo se da acceso a ellos

### Modelos

- **Qué es:** Bedrock da acceso a muchos modelos fundacionales y permite cambiar de uno a otro sin reescribir el código.
- **Datos concretos (proveedores que aparecen en la tabla):** AI21 Labs (Jamba 1.5 Large/Mini), Amazon (Ergo, Nova, Titan), Anthropic (Claude 5.x, 4.x y Claude 3 Haiku), Cohere (Rerank 3.5, Command R/R+, Embed), DeepSeek (V3.2, V3.1, R1), Google (Gemma 4 y Gemma 3), Luma AI (Ray2), Meta (Llama 3.x y Llama 4), MiniMax (M2.5, M2.1, M2), Mistral AI (por ejemplo Mistral Large 3, Pixtral Large, Voxtral), Moonshot AI (Kimi K3.1, K3, K2.5, K2 Thinking), NVIDIA (Nemotron), OpenAI (GPT-6, GPT-5.x, GPT OSS), Qwen (Qwen3), Stability AI (Stable Image, Stable Diffusion 3.5 Large), TwelveLabs (Pegasus, Marengo), Writer (Palmyra) y xAI (Grok 4.7, 4.6, 4.3), además de Z.AI (GLM 4.7, GLM 5, 5.3, 5.4). (https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html)
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html — "the ability to swap them in and out without rewriting code"

### Acceso a los modelos

- **Qué es:** Muchos modelos están activados por defecto si la cuenta tiene los permisos de AWS Marketplace adecuados. La primera vez que invocas un modelo de terceros, Bedrock inicia la suscripción automáticamente en segundo plano.
- **Datos concretos (todos de https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html):**
  - El acceso por defecto vale en todas las regiones comerciales de AWS donde el modelo esté disponible.
  - La suscripción automática puede tardar "up to 15 minutes". Una vez concedidos los permisos que faltaban, la suscripción puede tardar hasta 2 minutos en completarse. Si falta algún requisito, se devuelve `AccessDeniedException`.
  - Requisitos: tener los permisos `aws-marketplace:Subscribe`, `aws-marketplace:Unsubscribe` y `aws-marketplace:ViewSubscriptions`, y un método de pago válido. En los modelos de Anthropic anteriores a Claude Opus 4.7 también hay que rellenar un formulario de primer uso (FTU). El FTU no hace falta con el endpoint `bedrock-mantle`.
  - Algunos modelos piden un acceso adicional a nivel de cuenta. Si da `AccessDeniedException` aunque se cumplan los requisitos, hay que contactar con AWS Sales.
  - El formulario FTU se envía una vez por cuenta o una vez en la cuenta de administración de la organización, y lo heredan las demás cuentas de la organización. En las regiones opt-in hay que volver a rellenarlo. Límites de los campos: COMPANY_NAME, COMPANY_WEBSITE, INDUSTRY_OPTION y OTHER_INDUSTRY_OPTION tienen un máximo de 128 caracteres; USE_CASES, un máximo de 8192; INTENDED USERS vale 0 (interno), 1 (externo) o 2 (ambos).
  - Proveedores que no venden por AWS Marketplace (no tienen product key): Amazon, DeepSeek, Google, Meta, MiniMax, Mistral AI, Moonshot AI, NVIDIA, Qwen, xAI y Z.AI. Tampoco tienen product key los modelos open-weight de OpenAI (gpt-oss-120b, gpt-oss-20b, gpt-oss-safeguard-120b, gpt-oss-safeguard-20b) ni Writer Palmyra Vision 7B.
  - Denegar solo `aws-marketplace:Subscribe` no bloquea la primera invocación. Para bloquear el acceso hay que denegar `bedrock:InvokeModel` con una SCP o una política IAM.
  - Pasos por SDK/CLI: ListFoundationModelAgreementOffers → PutUseCaseForModelAccess (solo Anthropic) → CreateFoundationModelAgreement → GetFoundationModelAvailability → (opcional) DeleteFoundationModelAgreement. Hace falta la AWS CLI 2.27.42 o posterior. Los estados posibles son `AVAILABLE`, `PENDING`, `NOT_AVAILABLE` y `ERROR`.
  - En AWS GovCloud (US), los modelos de terceros deben activarse también en la cuenta comercial vinculada, en `us-east-1` o `us-west-2`. En GovCloud se usa la página Model access de la consola en `us-gov-west-1`.
- **Ejemplo:** La página muestra una política que deniega `aws-marketplace:Subscribe` para el product ID `prod-m5ilt4siql27k` (Claude 3.5 Sonnet). (https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html)
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html — "Access to many Amazon Bedrock foundation models is enabled by default"

## 3. Formas de hacer peticiones

### Petición normal (inferencia)

- **Qué es:** La inferencia consiste en generar una salida a partir de una entrada que se le da al modelo. Antes hay que darle al rol permisos para las acciones de invocación, y esos permisos dependen del endpoint que se use.
- **Datos concretos:** Endpoint `bedrock-runtime` (recomendado): Converse, Invoke, Chat Completions y Responses APIs. La política gestionada `AmazonBedrockFullAccess` ya cubre estos permisos. Endpoint `bedrock-mantle`: Responses API, Chat Completions y Messages API, con la política `AmazonBedrockMantleInferenceAccess`. Si la política se limita a recursos concretos, la Responses API en `bedrock-runtime` necesita además permisos sobre el proyecto por defecto de la cuenta. (https://docs.aws.amazon.com/bedrock/latest/userguide/inference.html)
- **Ejemplo:** Un rol que tenga `bedrock:InvokeModel` y `bedrock:InvokeModelWithResponseStream` puede invocar modelos por `bedrock-runtime`. (https://docs.aws.amazon.com/bedrock/latest/userguide/inference.html)
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/inference.html — "Inference is the process of generating an output from an input"

### Por lotes (batch inference)

- **Qué es:** Envías muchos prompts de una sola vez y las respuestas se generan de forma asíncrona. Las entradas se suben en archivos a un bucket de S3 y los resultados se recogen también en S3.
- **Datos concretos:** El formato de entrada puede ser el de `InvokeModel` o el de `Converse`. No funciona con modelos aprovisionados. Con el tipo `Converse` no admite tool calling: los registros que llevan `toolConfig` fallan con un error 400. Las salidas estructuradas sí funcionan con los dos tipos. Las notificaciones de cambio de estado pueden llegar por Amazon EventBridge. También existe la opción de enviar lotes con la OpenAI Batch API. (https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html)
- **Ejemplo:** (ejemplo propio) Clasificar 10.000 reseñas: se suben en un archivo a S3, se lanza un trabajo batch y después se descargan los resultados de S3.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html — "you can submit multiple prompts and generate responses asynchronously"

### Entre regiones (cross-Region inference)

- **Qué es:** Bedrock envía cada petición a otra región de AWS por medio de perfiles de inferencia. Hay dos tipos: geográficos (por ejemplo US o EU) y globales.
- **Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html):**
  - Geográfico: los datos se quedan dentro de la geografía (por ejemplo US, EU o APAC) y se paga el precio estándar. Un perfil US enruta, por ejemplo, a us-east-1, us-east-2 y us-west-2.
  - Global: enruta a cualquier región comercial compatible y ahorra "Approximately 10%". En las SCP hay que permitir `"aws:RequestedRegion": "unspecified"`.
  - El enrutamiento no tiene coste adicional. El precio se calcula según la región desde la que se llama.
  - Puede enrutar a regiones que no estén activadas manualmente en la cuenta.
  - Los datos viajan por la red de AWS, no por internet público, y van cifrados en tránsito.
  - CloudTrail registra las peticiones en la región de origen. El campo `additionalEventData.inferenceRegion` indica dónde se procesó cada una.
  - Los perfiles de inferencia no admiten Provisioned Throughput.
- **Ejemplo:** (ejemplo propio) Una empresa que tiene que cumplir normas de residencia de datos en la UE usa un perfil geográfico EU. Otra que solo quiere ahorrar usa el perfil global.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html — "There's no additional routing cost for using cross-Region inference."

### Capacidad reservada (Provisioned Throughput)

- **Qué es:** Compras un nivel de rendimiento más alto para un modelo a un coste fijo, que se factura por horas. Para usar un modelo personalizado es obligatorio comprarlo.
- **Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html):**
  - El precio por hora depende de tres cosas: el modelo (un modelo personalizado cuesta lo mismo que su modelo base), el número de Model Units (MUs) y el compromiso.
  - Una MU define cuántos tokens de entrada procesa y cuántos de salida genera por minuto, sumando todas las peticiones.
  - Compromisos: sin compromiso (se puede borrar en cualquier momento), 1 mes o 6 meses. Cuanto más largo el compromiso, mayor el descuento.
  - Se sigue facturando hasta que se borra. Para saber los detalles de una MU o pedir aumentos de límite, hay que contactar con el account manager.
- **Ejemplo:** (ejemplo propio) Una empresa compra 2 MUs con un compromiso de 1 mes para su modelo personalizado y no puede borrarlas antes de que termine ese mes.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html — "If you customized a model, you must purchase Provisioned Throughput"

## 4. Personalizar modelos: fine-tuning y destilación

### Fine-tuning

- **Qué es:** Consiste en entrenar un modelo fundacional para que funcione mejor en tareas concretas.
- **Datos concretos (modelos y región, según la tabla de https://docs.aws.amazon.com/bedrock/latest/userguide/custom-model-fine-tuning.html):**
  - Amazon, en us-east-1: Nova 2 Lite, Nova Canvas, Nova Lite, Nova Micro y Nova Pro.
  - Amazon, en us-east-1 y us-west-2: Titan Image Generator G1 v2 y Titan Multimodal Embeddings G1.
  - Anthropic, en us-west-2: Claude 3 Haiku (`anthropic.claude-3-haiku-20240307-v1:0:200k`).
  - Meta, en us-west-2: Llama 3.1 70B/8B Instruct, Llama 3.2 11B/1B/3B/90B Instruct y Llama 3.3 70B Instruct.
- **Ejemplo:** (ejemplo propio) Ajustar Nova Micro con ejemplos de respuestas de soporte de la empresa para que imite su estilo.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/custom-model-fine-tuning.html — "train a foundation model to improve performance on specific tasks"

### Destilación

- **Qué es:** Consiste en pasar el conocimiento de un modelo grande (el "profesor", teacher) a otro más pequeño, rápido y barato (el "alumno", student). Bedrock genera respuestas sintéticas con el profesor y con ellas hace fine-tuning del alumno.
- **Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/model-distillation.html):**
  - Los datos de entrenamiento son prompts guardados en archivos `.jsonl`. Se pueden añadir pares prompt-respuesta etiquetados como ejemplos de referencia ("golden examples").
  - También se pueden usar los registros de invocación (invocation logs), guardados en S3, con dos opciones: solo los prompts, o pares prompt-respuesta. En el segundo caso, el modelo profesor debe coincidir con el que aparece en los logs. Las respuestas se pueden filtrar con `requestMetadata`.
  - Las técnicas de síntesis de datos pueden ampliar el dataset hasta un máximo de 15k pares prompt-respuesta. Las llamadas al profesor se cobran a su tarifa on-demand.
  - Solo tú puedes acceder al modelo destilado. Bedrock no usa tus datos para entrenar modelos públicos.
- **Ejemplo:** (ejemplo propio) Usar un modelo grande como profesor para entrenar a uno pequeño que resuma tickets de soporte.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-distillation.html — "transferring knowledge from a larger more intelligent model (known as teacher)"

## 5. Guardrails

- **Qué es:** Son salvaguardas configurables que detectan y filtran contenido no deseado y protegen la información sensible, tanto en las entradas del usuario como en las respuestas del modelo. Los bloques de razonamiento quedan excluidos.
- **Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html):**
  - Content filters: categorías Hate, Insults, Sexual, Violence, Misconduct y Prompt Attack. La intensidad se ajusta por categoría. Existen en los tiers Classic y Standard. El tier Standard también revisa el código (comentarios, nombres de variables y funciones, cadenas de texto).
  - Denied topics: temas que se prohíben.
  - Word filters: palabras o frases que se bloquean. La coincidencia es de palabra o frase completa y no distingue mayúsculas de minúsculas.
  - Sensitive information filters: bloquean o enmascaran PII (por ejemplo SSN, fecha de nacimiento o dirección). Admiten expresiones regulares propias.
  - Contextual grounding checks: detectan alucinaciones o respuestas irrelevantes, por ejemplo en aplicaciones RAG.
  - Automated Reasoning checks: comprueban las respuestas contra un conjunto de reglas lógicas.
  - Se usan indicando el ID y la versión del guardrail en la llamada de inferencia, o por separado con la API `ApplyGuardrail`. Al crear un guardrail se genera un borrador de trabajo y luego se crean versiones.
  - La evaluación de solo una parte del prompt (mediante etiquetas) se hace con el SDK, no desde la consola.
- **Ejemplo:** La página menciona un centro de llamadas que usa guardrails para ocultar la PII en los resúmenes de las conversaciones.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html — "Amazon Bedrock Guardrails provides configurable safeguards"

## 6. Knowledge Bases

- **Qué es:** Permiten usar RAG (generación aumentada por recuperación): buscan en tus datos la información relevante para una consulta y la usan para mejorar la respuesta generada.
- **Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html):**
  - Hay dos tipos. El primero es la Managed Knowledge Base, que es la recomendada: Bedrock gestiona la ingesta, la indexación, el almacenamiento y la recuperación. Tiene conectores para Amazon S3, SharePoint, Confluence, Google Drive, OneDrive y Web Crawler, y permite filtrar permisos por documento con ACL (salvo con Web Crawler). Incluye Smart Parsing (PDF, PPTX, DOCX, audio, vídeo, documentos escaneados), Agentic Retrieval con razonamiento en varios pasos (multi-hop), integración con AgentCore Gateway (MCP) y AgentCore Observability.
  - El segundo es la Customer-managed Knowledge Base: tú gestionas el pipeline y el vector store (por ejemplo OpenSearch Serverless, Amazon Aurora o Amazon Neptune). Los conectores de terceros, los permisos por documento y la integración con AgentCore Gateway solo están en la versión Managed.
  - Las knowledge bases incluyen citas a la fuente original, permiten buscar con imágenes y admiten modelos de reranking.
- **Ejemplo:** (ejemplo propio) Un chatbot interno que responde preguntas sobre las políticas de la empresa usando documentos guardados en SharePoint, con citas a la fuente.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html — "you can integrate proprietary information into your generative-AI applications"

## 7. Evaluación de modelos

- **Qué es:** Sirve para medir el rendimiento de modelos y knowledge bases, estén dentro o fuera de Bedrock. Puede hacerse con métricas automáticas, con LLMs o con evaluadores humanos.
- **Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html):**
  - Tipos de trabajo:
    - Evaluación programática, con un dataset propio o con uno integrado.
    - Evaluación con trabajadores humanos, que pueden ser empleados o expertos del sector.
    - Evaluación con un modelo juez: un segundo LLM puntúa cada respuesta y la explica.
    - Evaluación de RAG con LLMs, que necesita un dataset con la "ground truth" (la respuesta esperada).
  - Métricas que se mencionan: la robustez semántica de un modelo y la corrección de una knowledge base.
  - Modelos que se pueden evaluar: modelos fundacionales, modelos de Bedrock Marketplace, modelos personalizados, modelos importados, prompt routers y modelos con Provisioned Throughput.
- **Ejemplo:** (ejemplo propio) Comparar dos modelos usando un tercero como juez que puntúa sus respuestas a 100 preguntas.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html — "The second LLM scores the response and provides an explanation"

## 8. Agentes

- **Qué es:** Agentes autónomos que coordinan el modelo, las fuentes de datos, las aplicaciones y la conversación con el usuario. Llaman a APIs para ejecutar acciones y consultan knowledge bases.
- **Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html):**
  - Amazon Bedrock Agents ahora se llama Agents Classic y ya no admite nuevas altas. Quien ya lo usaba puede seguir usándolo. Para agentes definidos por código, la página remite a Amazon Bedrock AgentCore y al Strands Agents SDK.
  - Bedrock gestiona la ingeniería de prompts, la memoria, la monitorización, el cifrado, los permisos y las llamadas a APIs.
  - Cada agente necesita al menos un action group o una knowledge base asociada. Las plantillas de prompt se pueden personalizar para el preprocesamiento, la orquestación, la generación con knowledge base y el posprocesamiento.
  - Las pruebas se hacen con `TSTALIASID` y con trazas (traces). Para desplegar se crea un alias que apunta a una versión del agente.
- **Ejemplo:** La página pone como ejemplos un agente que tramita reclamaciones de seguros y otro que gestiona reservas de viaje.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html — "You can no longer sign up for Amazon Bedrock Agents"

## 9. Cuotas y límites

- **Qué es:** Cada cuenta de AWS tiene cuotas por defecto (antes se llamaban límites) que controlan el uso de Bedrock. La inferencia se limita por consumo de tokens.
- **Datos concretos (https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html):**
  - Las cuotas se consultan en Service Quotas o en la AWS General Reference.
  - Algunos modelos consumen tokens a un ritmo más alto.
  - Los modelos de embeddings se limitan por peticiones por minuto (RPM), no por tokens por minuto (TPM).
  - Los endpoints `bedrock-runtime` y `bedrock-mantle` tienen cuotas separadas, aunque se llame al mismo modelo.
  - Las cuotas por defecto pueden cambiar según la región, la antigüedad de la cuenta, el historial de uso y de pagos, o el uso fraudulento, y pueden quedar por debajo de los valores publicados.
  - Los aumentos de cuota no se conceden automáticamente.
- **Ejemplo:** (ejemplo propio) Para un modelo de embeddings, la capacidad se planifica con la cuota RPM y no con la TPM.
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html — "Quota increases aren't granted automatically."

## Lo que no está en las fuentes

- Los valores numéricos de las cuotas (TPM, RPM, número de trabajos batch, etc.). La página de cuotas remite a la AWS General Reference y a otras subpáginas que no son obligatorias.
- Los precios concretos: cuánto cuesta una MU, el descuento de batch o la tarifa por token. Las páginas remiten a Amazon Bedrock Pricing.
- Cuántos tokens por minuto da exactamente una Model Unit.
- Los requisitos para elegir los modelos profesor y alumno en la destilación, y qué modelos se pueden destilar. Eso está en la página de prerrequisitos, que no es obligatoria.
- Los hiperparámetros de fine-tuning y el formato de los datos de entrenamiento.
- Los vector stores compatibles más allá de los tres que se nombran, y los modelos de embeddings de las Knowledge Bases.
- Las métricas concretas de la evaluación automática y los datasets integrados.
- La lista de regiones y modelos compatibles con batch, cross-Region, Provisioned Throughput y Guardrails. Están en subpáginas que no son obligatorias.
- Los límites de tamaño de los guardrails: número de temas, palabras, etc.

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
