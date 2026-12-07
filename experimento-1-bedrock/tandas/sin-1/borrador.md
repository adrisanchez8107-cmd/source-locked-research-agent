# Amazon Bedrock: resumen de la documentación oficial

Todo lo que sigue sale de las 14 páginas obligatorias de la guía de usuario de Amazon Bedrock (docs.aws.amazon.com), leídas el 2026-12-06. Los nombres de modelos, versiones y fechas son los que aparecen en esas páginas ese día.

## 1. Qué es Amazon Bedrock

- **Qué es:** Es un servicio totalmente gestionado de AWS que da acceso seguro y de nivel empresarial a modelos fundacionales (foundation models) de varias empresas de IA, para crear y escalar aplicaciones de IA generativa.
- **Datos concretos:**
  - Soporta "100+ foundation models" de proveedores como Amazon, Anthropic, DeepSeek, Moonshot AI, MiniMax, OpenAI y xAI.
  - Para aplicaciones nuevas se recomienda el endpoint `bedrock-runtime`.
  - La página de inicio enseña ejemplos con cinco APIs: Messages API, Responses API, Chat Completions API, Converse API e Invoke API.
  - Según la guía rápida, la primera llamada a la API se puede escribir "en menos de cinco minutos".
  - Novedades que aparecen: OpenAI GPT-6 Astra (ventana de contexto de 1.050.000 tokens compartida entre entrada y salida, hasta 128.000 tokens de salida); Grok 4.6 de xAI (contexto de 500K, niveles de razonamiento low, medium, high y xhigh); GPT-5.6 Sol, Terra y Luna en `bedrock-runtime`, con inferencia entre regiones Global y Geo; Daybreak Red y Daybreak Blue (modelos de ciberseguridad con disponibilidad limitada); Web Search en US East (N. Virginia), US East (Ohio) y US West (Oregon).
- **Ejemplo:** Un programa en Python usa `boto3.client('bedrock-runtime', region_name='us-east-1')` y llama a `converse` con el modelo `anthropic.claude-opus-4-7` para hacerle una pregunta (sale de la fuente).
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html — cita: "Amazon Bedrock is a fully managed service that provides secure, enterprise-grade access"

## 2. Modelos y cómo se da acceso a ellos

### 2.1 Catálogo de modelos

- **Qué es:** Bedrock da acceso a muchos modelos fundacionales y permite cambiar de uno a otro sin reescribir el código. La página "Models at a glance" los ordena por proveedor.
- **Datos concretos:** La tabla tiene 20 proveedores: AI21 Labs (Jamba 1.5 Large/Mini), Amazon (Ergo-1.0; Nova: Multimodal Embeddings, Nova 2 Lite, Nova 2.5 Sonic, Nova 2 Sonic, Canvas, Lite, Micro, Pro, Reel; Titan Embeddings), Anthropic (Claude 5.x, como Opus 5.5, Sonnet 5.5 y Haiku 5.5; Claude 4.x, como Opus 4.8 y 4.7; Claude 3 Haiku), Cohere (Rerank 3.5, Command R/R+, Embed v4, etc.), DeepSeek (V3.2, V3.1, R1), Google (Gemma 4 y Gemma 3), Luma AI (Ray2), Meta (Llama 3.x y Llama 4 Maverick/Scout 17B), MiniMax (M2.5, M2.1, M2), Mistral AI (Mistral Large 3, Pixtral Large, Devstral 2 123B, etc.), Moonshot AI (Kimi K3.1 Pro - Highspeed, K3, K2.5, K2 Thinking), NVIDIA (familia Nemotron), OpenAI (GPT-6.x, GPT-5.x, GPT OSS), Qwen (Qwen3), Stability AI (Stable Image, Stable Diffusion 3.5 Large), TwelveLabs (Pegasus, Marengo), Writer (Palmyra X4, X5, Vision 7B), xAI (Grok 4.7, 4.6, 4.3) y Z.AI (GLM 4.7, 5, 5.3, 5.4).
- **Ejemplo:** Una aplicación que usa Claude Sonnet 4.6 puede pasar a Nova Pro cambiando el identificador del modelo y sin tocar el resto del código (ejemplo propio, basado en lo que dice la fuente de cambiar modelos "without rewriting code").
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html — cita: "the ability to swap them in and out without rewriting code"

### 2.2 Acceso a los modelos

- **Qué es:** Muchos modelos vienen activados por defecto si la cuenta tiene los permisos de AWS Marketplace adecuados. La primera vez que se invoca un modelo de terceros, Bedrock lanza la suscripción automáticamente en segundo plano.
- **Datos concretos:**
  - El acceso por defecto se aplica en todas las regiones comerciales de AWS donde el modelo está disponible.
  - La suscripción automática puede tardar "up to 15 minutes". Después de dar los permisos que falten, puede tardar hasta 2 minutos más. Mientras tanto se puede recibir `AccessDeniedException`.
  - Requisitos: permisos IAM `aws-marketplace:Subscribe`, `aws-marketplace:Unsubscribe` y `aws-marketplace:ViewSubscriptions`; un método de pago válido; y, para modelos de Anthropic anteriores a Claude Opus 4.7, rellenar el formulario First Time Use (FTU). El FTU no hace falta con el endpoint `bedrock-mantle`.
  - El FTU se envía una vez por cuenta, o una vez en la cuenta de gestión de la organización (las demás cuentas lo heredan). En las regiones opt-in hay que enviarlo otra vez. Límites de los campos: nombre de empresa, web e industria con un máximo de 128 caracteres; casos de uso, 8192. "Intended users" vale 0 (interno), 1 (externo) o 2 (ambos).
  - Algunos modelos necesitan además un acceso extra a nivel de cuenta, que se pide a AWS Sales.
  - Al usar un modelo de terceros por primera vez se acepta su EULA. La fuente recomienda que las organizaciones que quieran revisar la EULA antes bloqueen el acceso con SCP o IAM.
  - Negar solo `aws-marketplace:Subscribe` "will not block the first model invocation". Para bloquear de verdad hay que negar `bedrock:InvokeModel`.
  - Estos proveedores no venden por AWS Marketplace y no tienen product key: Amazon, DeepSeek, Google, Meta, MiniMax, Mistral AI, Moonshot AI, NVIDIA, Qwen, xAI y Z.AI. Tampoco tienen product key los gpt-oss (120b, 20b, safeguard-120b, safeguard-20b) ni Writer Palmyra Vision 7B.
  - Gestión por SDK/CLI (requiere AWS CLI 2.27.42 o posterior): `ListFoundationModelAgreementOffers`, `PutUseCaseForModelAccess`, `CreateFoundationModelAgreement`, `GetFoundationModelAvailability` (estados AVAILABLE, PENDING, NOT_AVAILABLE, ERROR) y `DeleteFoundationModelAgreement`.
  - En AWS GovCloud (US) se usa la página "Model access" en `us-gov-west-1`. Para modelos de terceros también hay que activar el acceso en la cuenta comercial vinculada, en `us-east-1` o `us-west-2`.
- **Ejemplo:** Un desarrollador abre un modelo del catálogo en el playground de la consola y Bedrock inicia la suscripción en esa primera invocación, sin que haga falta pedir acceso (sale de la fuente).
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html — cita: "Access to many Amazon Bedrock foundation models is enabled by default"

## 3. Formas de hacer peticiones

### 3.1 Petición normal (inferencia)

- **Qué es:** La inferencia es generar una salida a partir de una entrada que se le da a un modelo. Antes hay que dar al rol permisos sobre las acciones de invocación del endpoint que se use.
- **Datos concretos:**
  - El endpoint recomendado para aplicaciones nuevas es `bedrock-runtime`, que sirve las APIs Converse, Invoke, Chat Completions y Responses. Permisos: entre otros, `bedrock:InvokeModel` y `bedrock:InvokeModelWithResponseStream`, o la política gestionada `AmazonBedrockFullAccess`.
  - El endpoint `bedrock-mantle` sirve las APIs Responses, Chat Completions y Messages. Permisos: `bedrock-mantle:CreateInference` y otros, o la política `AmazonBedrockMantleInferenceAccess`.
  - Si la política se limita a recursos concretos, la Responses API en `bedrock-runtime` necesita también permiso sobre el proyecto por defecto de la cuenta (`project/default`).
  - Otros temas de la página: parámetros de inferencia, salidas JSON validadas, razonamiento e inferencia optimizada para latencia.
- **Ejemplo:** Un chatbot manda cada mensaje del usuario con la Converse API y espera la respuesta (ejemplo propio).
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/inference.html — cita: "Inference is the process of generating an output from an input"

### 3.2 Por lotes (batch inference)

- **Qué es:** Permite mandar muchos prompts juntos y recibir las respuestas de forma asíncrona. Los prompts se ponen en archivos dentro de un bucket de S3 y los resultados se guardan también en S3.
- **Datos concretos:**
  - Los datos de entrada pueden ir en formato `InvokeModel` o `Converse`.
  - No funciona con modelos provisionados (Provisioned Throughput).
  - Con el tipo `Converse` no admite tool calling: los registros con `toolConfig` fallan con error 400. Para usar herramientas hay que usar el tipo `InvokeModel`. Las salidas estructuradas sí funcionan con los dos tipos.
  - Se pueden recibir avisos de cambio de estado por Amazon EventBridge. También se puede usar la OpenAI Batch API.
  - La página no da precios ni cuotas: remite a la página de precios y a la AWS General Reference.
- **Ejemplo:** Clasificar 10.000 reseñas por la noche: se suben en un archivo a S3, se lanza el trabajo y por la mañana se descargan los resultados (ejemplo propio).
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html — cita: "submit multiple prompts and generate responses asynchronously"

### 3.3 Entre regiones (cross-Region inference)

- **Qué es:** Envía las peticiones a otras regiones de AWS mediante perfiles de inferencia (inference profiles). Hay dos tipos: geográficos (por ejemplo US o EU), que se quedan dentro de esa zona, y globales, que pueden usar cualquier región comercial.
- **Datos concretos:**
  - Geográfico: los datos se quedan dentro de la zona (US, EU, APAC) y se cobra el precio estándar. Un perfil US, por ejemplo, usa us-east-1, us-east-2 y us-west-2. La fuente lo recomienda cuando hay requisitos de residencia de datos.
  - Global: enruta a cualquier región comercial y ahorra "Approximately 10%". En las SCP hay que permitir `"aws:RequestedRegion": "unspecified"`.
  - No hay coste extra por el enrutamiento. El precio depende de la región desde la que se llama al perfil.
  - Puede usar regiones que no se han activado a mano en la cuenta.
  - Los datos viajan por la red de AWS, no por internet público, y van cifrados en tránsito.
  - CloudTrail registra las peticiones en la región de origen. El campo `additionalEventData.inferenceRegion` dice dónde se procesó cada una.
  - Los perfiles de inferencia no admiten Provisioned Throughput.
- **Ejemplo:** Una empresa europea con normas de residencia de datos usa un perfil EU para que las peticiones se procesen solo en regiones europeas (ejemplo propio, basado en la recomendación de la fuente).
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html — cita: "There's no additional routing cost for using cross-Region inference."

### 3.4 Capacidad reservada (Provisioned Throughput)

- **Qué es:** Se compra un nivel de rendimiento (throughput) más alto para un modelo a un coste fijo, que se cobra por horas. Es obligatorio para poder usar un modelo personalizado.
- **Datos concretos:**
  - El precio por hora depende de tres cosas: el modelo (un modelo personalizado cuesta lo mismo que su modelo base), el número de Model Units (MU) y el compromiso de permanencia.
  - Cada MU da un número fijo de tokens de entrada que puede procesar y de tokens de salida que puede generar por minuto. Para conocer esos valores y el precio por MU hay que hablar con el account manager de AWS.
  - Compromisos posibles: sin compromiso (se puede borrar cuando se quiera), 1 mes o 6 meses. Cuanto más largo, más barata la hora.
  - Se sigue cobrando hasta que se borra el Provisioned Throughput.
- **Ejemplo:** Una empresa con tráfico alto y constante compra 2 MU con compromiso de 6 meses para pagar menos por hora (ejemplo propio).
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html — cita: "If you customized a model, you must purchase Provisioned Throughput"

## 4. Personalizar modelos

### 4.1 Fine-tuning

- **Qué es:** Entrenar un modelo fundacional para que funcione mejor en tareas concretas.
- **Datos concretos (modelos que se pueden ajustar y región):**
  - Amazon: Nova 2 Lite, Nova Canvas, Nova Lite, Nova Micro y Nova Pro (us-east-1); Titan Image Generator G1 v2 y Titan Multimodal Embeddings G1 (us-east-1 y us-west-2).
  - Anthropic: Claude 3 Haiku (us-west-2).
  - Meta: Llama 3.1 70B y 8B Instruct; Llama 3.2 11B, 1B, 3B y 90B Instruct; Llama 3.3 70B Instruct (todos en us-west-2).
  - Ejemplos de ID de modelo: `amazon.nova-pro-v1:0:300k`, `anthropic.claude-3-haiku-20240307-v1:0:200k`, `meta.llama3-1-8b-instruct-v1:0:128k`.
  - Los hiperparámetros están en otra página ("Custom model hyperparameters").
- **Ejemplo:** Ajustar Claude 3 Haiku en us-west-2 con ejemplos de respuestas del soporte técnico de una empresa (ejemplo propio).
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/custom-model-fine-tuning.html — cita: "train a foundation model to improve performance on specific tasks"

### 4.2 Destilación (distillation)

- **Qué es:** Pasar el conocimiento de un modelo grande (el "teacher") a uno más pequeño, rápido y barato (el "student"). Bedrock genera datos sintéticos con el teacher y con ellos ajusta el student.
- **Datos concretos:**
  - Los datos de entrenamiento son prompts guardados en archivos `.jsonl`. Se pueden añadir pares prompt-respuesta etiquetados, que sirven como "golden examples".
  - También se pueden usar los registros de invocación (invocation logs) guardados en S3. Hay dos opciones: usar solo los prompts o usar los pares prompt-respuesta. Con los pares, el teacher del trabajo tiene que ser el mismo modelo que aparece en los registros. Se puede filtrar por `requestMetadata`.
  - Si Bedrock usa sus técnicas de síntesis de datos, se cobran aparte las llamadas al teacher a precio on-demand. El conjunto puede crecer hasta un máximo de 15k pares prompt-respuesta.
  - El conjunto aumentado se divide en entrenamiento y validación, y solo el de entrenamiento se usa para ajustar el student.
  - Solo el cliente puede acceder al modelo destilado. Bedrock no usa sus datos para entrenar otros modelos de uso público.
- **Ejemplo:** Usar un modelo grande como teacher para enseñar a uno pequeño a resumir tickets de soporte, y luego usar el pequeño en producción para gastar menos (ejemplo propio).
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-distillation.html — cita: "transferring knowledge from a larger more intelligent model (known as teacher)"

## 5. Guardrails

- **Qué es:** Son protecciones configurables que detectan y filtran contenido no deseado y protegen la información sensible, tanto en lo que escribe el usuario como en lo que responde el modelo. No se aplican a los bloques de razonamiento.
- **Datos concretos:**
  - Filtros disponibles:
    - **Content filters:** categorías Hate, Insults, Sexual, Violence, Misconduct y Prompt Attack, con fuerza configurable. Funcionan con texto e imagen.
    - **Denied topics:** temas prohibidos que define el cliente.
    - **Word filters:** palabras o frases propias. No distinguen mayúsculas y buscan la palabra o frase completa. Hay una opción lista para usar contra palabrotas.
    - **Sensitive information filters:** bloquean o enmascaran datos personales (PII) como SSN, fecha de nacimiento o dirección. Admiten expresiones regulares propias.
    - **Contextual grounding checks:** detectan alucinaciones o respuestas que no tienen que ver con la pregunta, por ejemplo en aplicaciones RAG.
    - **Automated Reasoning checks:** comprueban las respuestas contra reglas lógicas.
  - Hay dos niveles, Classic y Standard. El Standard detecta también contenido dañino dentro de código (comentarios, nombres de variables y funciones, literales de texto).
  - Al crear un guardrail hay un borrador de trabajo y una ventana de prueba. Después se crea una versión.
  - Se puede usar en la llamada de inferencia indicando el ID y la versión del guardrail, o por separado con la API `ApplyGuardrail`, sin invocar ningún modelo.
  - Evaluar solo una parte del prompt (con etiquetas) solo se puede hacer con el SDK, no desde la consola.
- **Ejemplo:** Un call center oculta los datos personales de los clientes en los resúmenes de conversaciones (sale de la fuente).
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html — cita: "provides configurable safeguards to help you build safe generative AI applications"

## 6. Knowledge Bases

- **Qué es:** Permiten añadir información propia a las aplicaciones mediante RAG (Retrieval Augmented Generation). Ante una consulta, buscan en los datos del cliente la información relevante y la usan para mejorar la respuesta.
- **Datos concretos:**
  - Hay dos tipos:
    - **Managed Knowledge Base (la recomendada):** Bedrock se encarga de la ingesta, el indexado, el almacenamiento y la recuperación. Tiene conectores para Amazon S3, SharePoint, Confluence, Google Drive, OneDrive y Web Crawler, y filtra permisos por documento con ACL (salvo en Web Crawler). Incluye Smart Parsing (PDF, PPTX, DOCX, audio, vídeo, documentos escaneados), Agentic Retrieval (razonamiento multi-hop y subconsultas) e integración con AgentCore Gateway y AgentCore Observability.
    - **Customer-managed Knowledge Base:** el cliente monta su propio pipeline RAG con su almacén vectorial (OpenSearch Serverless, Amazon Aurora, Amazon Neptune). Los conectores de terceros, los permisos por documento y la integración con AgentCore Gateway solo existen en la versión Managed.
  - Qué permiten hacer: responder con información de las fuentes, citar la fuente original, extraer imágenes de documentos, buscar usando imágenes y usar modelos de reranking.
  - Otras formas de crearlas: conectadas a datos estructurados, con un índice Amazon Kendra GenAI o con grafos de Amazon Neptune Analytics.
- **Ejemplo:** Un asistente interno que responde dudas sobre las políticas de RR. HH. buscando en documentos de SharePoint y citando el documento de origen (ejemplo propio).
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html — cita: "you can integrate proprietary information into your generative-AI applications"

## 7. Evaluación de modelos

- **Qué es:** Sirve para medir el rendimiento de modelos y bases de conocimiento, sean de Bedrock o externos. Puede hacerse con métricas automáticas, con otro LLM o con evaluadores humanos.
- **Datos concretos:**
  - Tipos de trabajo:
    - **Programáticos (automáticos):** con un conjunto de prompts propio o uno incluido en el servicio.
    - **Con trabajadores humanos:** empleados o expertos del sector.
    - **Con un modelo juez:** un segundo LLM puntúa cada respuesta y explica la nota.
    - **Evaluaciones RAG con LLM:** el conjunto de datos debe incluir la "ground truth", es decir, los textos y respuestas esperados.
  - Ejemplos de métricas: la robustez semántica de un modelo y la corrección de una base de conocimiento.
  - Modelos que se pueden evaluar: fundacionales, de Bedrock Marketplace, personalizados, importados, prompt routers y modelos con Provisioned Throughput.
- **Ejemplo:** Comparar dos modelos usando un LLM juez que puntúa sus respuestas a 100 preguntas de soporte (ejemplo propio).
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html — cita: "The second LLM scores the response and provides an explanation"

## 8. Agentes

- **Qué es:** Amazon Bedrock Agents permite crear agentes autónomos. Coordinan modelos, fuentes de datos, aplicaciones y conversaciones, llaman a APIs para hacer acciones y consultan bases de conocimiento.
- **Datos concretos:**
  - **Aviso importante:** ya no se admiten altas nuevas en Amazon Bedrock Agents, que ahora se llama "Agents Classic". Quien ya lo use puede seguir usándolo. Para agentes definidos en código, la página remite a Amazon Bedrock AgentCore y al Strands Agents SDK.
  - Qué hacen: dividir una tarea en pasos, pedir datos al usuario conversando, llamar a las APIs de la empresa y consultar fuentes de datos.
  - Bedrock gestiona la ingeniería de prompts, la memoria, la monitorización, el cifrado, los permisos y la llamada a APIs.
  - Pasos: (opcional) crear una base de conocimiento; configurar el agente con al menos un action group o una base de conocimiento; (opcional) cambiar las plantillas de prompt de pre-procesamiento, orquestación, generación de respuesta y post-procesamiento; probarlo con `TSTALIASID` y revisar las trazas; crear un alias que apunte a una versión; y llamar al alias desde la aplicación.
- **Ejemplo:** Un agente que ayuda a los clientes a tramitar reclamaciones de seguros o a hacer reservas de viaje (sale de la fuente).
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html — cita: "You can no longer sign up for Amazon Bedrock Agents"

## 9. Cuotas y límites

- **Qué es:** Cada cuenta de AWS tiene cuotas por defecto (antes se llamaban límites). La inferencia se limita sobre todo por el uso de tokens.
- **Datos concretos:**
  - Las cuotas se consultan en Service Quotas (eligiendo Amazon Bedrock) o en la AWS General Reference.
  - Algunos modelos consumen tokens más rápido que otros.
  - Los modelos de embeddings son una excepción: se limitan por peticiones por minuto (RPM), no por tokens por minuto (TPM).
  - `bedrock-runtime` y `bedrock-mantle` tienen cuotas distintas por modelo, aunque se llame al mismo modelo.
  - Las cuotas por defecto pueden cambiar según la región, la antigüedad de la cuenta, el historial de uso y de pagos, el uso fraudulento o una ampliación aprobada. Por eso pueden ser más bajas que las publicadas.
  - Las ampliaciones de cuota no se conceden automáticamente.
  - Esta página no da cifras concretas de cuotas.
- **Ejemplo:** Antes de lanzar un servicio de búsqueda con embeddings, el equipo calcula cuántas peticiones por minuto necesita y pide una ampliación de la cuota RPM (ejemplo propio).
- **Fuente:** https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html — cita: "Quota increases aren't granted automatically."

## Lo que no está en las fuentes

- **Precios concretos** (por token, por MU por hora, descuento de batch): las páginas remiten a https://aws.amazon.com/bedrock/pricing/, que no he leído. El único dato de coste es el ahorro de alrededor del 10 % de la inferencia global.
- **Cifras de cuotas** (TPM, RPM, tamaño máximo de un trabajo batch, número de knowledge bases, etc.): están en la AWS General Reference y en las subpáginas de cuotas, que no he leído.
- **Tokens por minuto de una Model Unit:** la página dice que hay que preguntar al account manager.
- **Requisitos de datos del fine-tuning** (formato, tamaño mínimo y máximo, hiperparámetros): la página obligatoria solo trae la tabla de modelos y regiones.
- **Lista de modelos teacher/student para destilación**, de modelos con batch, de regiones y modelos de los perfiles cross-Region y de modelos con Provisioned Throughput: están en subpáginas que no he leído.
- **Métricas concretas de evaluación** (aparte de robustez semántica y corrección) y los nombres de los conjuntos de datos incluidos.
- **Detalles de AgentCore y Strands Agents SDK**, que ahora sustituyen a Agents Classic para agentes nuevos.
- **Idiomas que admiten los Guardrails** y diferencias completas entre los niveles Classic y Standard.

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
