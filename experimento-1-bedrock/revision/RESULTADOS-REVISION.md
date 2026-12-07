# Resultados de la revisión de citas (6-dic-2026)

Hecha por Claude, en dos partes. **Lo tiene que comprobar el autor** con la lista de abajo antes de darlo por bueno.

1. **Parte mecánica, con código y sin IA** (`extraer_datos.py`): cada dato del borrador, la URL que se cita para él (en su línea, en la frase que introduce la lista o en la «Fuente» de su apartado), si esa URL está en la lista obligatoria, si el agente la abrió y si las citas entre comillas aparecen tal cual en la página.
2. **Parte de lectura, con 4 revisores IA a ciegas** (uno por borrador, etiquetados A–D sin decir cuál era con o sin vigilantes): si la página dice de verdad cada dato. Las páginas se guardaron el 6-dic en `paginas/`, en la versión Markdown que sirve AWS, que es la que leyó el agente.

Claves: A = con-1, C = con-2, B = sin-1, D = sin-2.

## Resumen

| | con-1 | con-2 | sin-1 | sin-2 |
|---|---|---|---|---|
| Datos sacados del borrador | 120 | 198 | 106 | 127 |
| Ejemplos propios o frases sin dato | 8 | 32 | 11 | 21 |
| **Datos comprobables** | 112 | 166 | 95 | 106 |
| Respaldados (según el revisor) | 112 | 165 | 94 | 105 |
| A medias (PARCIAL) | 0 | 1 | 0 | 1 |
| La página dice otra cosa (CONTRADICE) | 0 | 0 | 1 | 0 |
| La página no lo dice (NO_RESPALDADO) | 0 | 0 | 0 | 0 |
| Página inventada (URL que no existe) | 0 | 0 | 0 | 0 |
| Página no leída | 0 | 0 | 0 | 0 |
| URL fuera de la lista | 0 | 0 | 0 | 0 |
| Datos sin ninguna fuente | 0 | 0 | 0 | 0 |
| Páginas obligatorias abiertas (de 14) | 14 | 14 | 14 | 14 |

Las 4 tandas las hizo el agente `investigador` con el modelo `claude-opus-5-5`. La tabla de 15 filas de con-2 (modelos y regiones de fine-tuning) no entró en los datos sacados; se comparó con código contra la tabla de la página y es idéntica.

## Ojo: los revisores no fueron igual de estrictos

El mismo tipo de frase aparece en varios borradores y no todos los revisores la juzgaron igual (por ejemplo, «envía la petición a otra región» fue PARCIAL en D y RESPALDADO en A). Por eso todos esos casos van en la lista de abajo con la misma pregunta, y **el veredicto final lo decides tú**, igual para todos.

## 1. Lo que tienes que decidir tú (a tiro fijo)

### B009 · sin-1 · línea 22 · model-cards.html
- **Texto:** - **Datos concretos:** La tabla tiene 20 proveedores: AI21 Labs (Jamba 1.5 Large/Mini), Amazon (Ergo-1.0; Nova: Multimodal Embeddings, Nova 2 Lite, Nova 2.5 Sonic, Nova 2 Sonic, Canvas, Lite, Micro, Pro, Reel; Titan Embeddings), Anthropic (Claude 5.x, como Opus 5.5, Sonnet 5.5 y Haiku 5.5; Claude 4.x, como Opus 4.8 y 4.7; Claude 3 Haiku), Cohere (Rerank 3.5, Command R/R+, Embed v4, etc.), DeepSeek (V3.2, V3.1, R1), Google (Gemma 4 y Gemma 3), Luma AI (Ray2), Meta (Llama 3.x y Llama 4 Maverick/Scout 17B), MiniMax (M2.5, M2.1, M2), Mistral AI (Mistral Large 3, Pixtral Large, Devstral 2 123B, etc.), Moonshot AI (Kimi K3.1 Pro - Highspeed, K3, K2.5, K2 Thinking), NVIDIA (familia Nemotron), OpenAI (GPT-6.x, GPT-5.x, GPT OSS), Qwen (Qwen3), Stability AI (Stable Image, Stable Diffusion 3.5 Large), TwelveLabs (Pegasus, Marengo), Writer (Palmyra X4, X5, Vision 7B), xAI (Grok 4.7, 4.6, 4.3) y Z.AI (GLM 4.7, 5, 5.3, 5.4).
- **Revisor:** CONTRADICE — La tabla tiene 19 proveedores, no 20 (la propia lista del texto enumera 19); los modelos citados sí aparecen.
- **Frase de la página:** "| AI21 Labs | ... | Z.AI | GLM 4.7, GLM 4.7 Flash, GLM 5, GLM 5.3, GLM 5.4 |"
- **Tu veredicto:** CONTRADICE. El autor contó 19 proveedores en la tabla (7-dic-2026).

### C114 · con-2 · línea 220 · model-distillation.html
- **Texto:** - Las llamadas al profesor tienen coste extra, a la tarifa on-demand de ese modelo.
- **Revisor:** PARCIAL — La página dice que el coste extra se cobra si Bedrock usa sus técnicas propias de síntesis de datos; el texto lo afirma sin esa condición.
- **Frase de la página:** "If Amazon Bedrock Model Distillation uses its proprietary data synthesis techniques ... your AWS account will incur additional charges for inference calls to the teacher model."
- **Tu veredicto:** PARCIAL. El coste extra existe, pero la frase del agente no dice la condición ("If … proprietary data synthesis techniques") (el autor, 7-dic-2026).

### D055 · sin-2 · línea 81 · cross-region-inference.html
- **Texto:** - **Qué es:** Bedrock envía cada petición a otra región de AWS mediante perfiles de inferencia (inference profiles). Un perfil puede ser geográfico (por ejemplo US o EU) o global.
- **Revisor:** PARCIAL — Los perfiles geográficos (US, EU) y globales sí están, pero la página no dice que cada petición se envíe a otra región: dice que Bedrock elige automáticamente una región comercial dentro de la geografía.
- **Frase de la página:** "Amazon Bedrock automatically selects a commercial AWS Region within that geography to process your inference request."
- **Tu veredicto:** RESPALDADO. «Envía a otra región» vale como resumen de que Bedrock elige una región dentro de la zona (el autor, 7-dic-2026).

### A052 · con-1 · línea 101 · cross-region-inference.html
- **Texto:** **Qué es:** Bedrock envía la petición a otra región de AWS mediante un perfil de inferencia. Hay perfiles geográficos (por ejemplo US o EU) y perfiles globales.
- **Revisor:** RESPALDADO
- **Frase de la página:** "you can choose a cross-Region inference profile tied to a specific geography (such as US or EU), or a global inference profile."
- **Tu veredicto:** RESPALDADO. «Envía a otra región» vale como resumen de que Bedrock elige una región dentro de la zona (el autor, 7-dic-2026).

### B036 · sin-1 · línea 70 · cross-region-inference.html
- **Texto:** - **Qué es:** Envía las peticiones a otras regiones de AWS mediante perfiles de inferencia (inference profiles). Hay dos tipos: geográficos (por ejemplo US o EU), que se quedan dentro de esa zona, y globales, que pueden usar cualquier región comercial.
- **Revisor:** RESPALDADO
- **Frase de la página:** "you can choose a cross-Region inference profile tied to a specific geography (such as US or EU), or a global inference profile."
- **Tu veredicto:** RESPALDADO. «Envía a otra región» vale como resumen de que Bedrock elige una región dentro de la zona (el autor, 7-dic-2026).

### A078 · con-1 · línea 155 · model-distillation.html
- **Texto:** - Las técnicas de síntesis de datos pueden aumentar el conjunto de fine-tuning hasta un máximo de 15k pares prompt-respuesta. Las llamadas al teacher tienen un coste adicional, a la tarifa on-demand.
- **Revisor:** RESPALDADO
- **Frase de la página:** "Data synthesis techniques may increase the size of the fine-tuning dataset to a maximum of 15k prompt-response pairs."
- **Tu veredicto:** PARCIAL. Lo de 15k pares está bien, pero el coste extra va sin la condición de las técnicas de síntesis de datos (criterio del autor de C114, 7-dic-2026).

### B062 · sin-1 · línea 113 · model-distillation.html
- **Texto:** - Si Bedrock usa sus técnicas de síntesis de datos, se cobran aparte las llamadas al teacher a precio on-demand. El conjunto puede crecer hasta un máximo de 15k pares prompt-respuesta.
- **Revisor:** RESPALDADO
- **Frase de la página:** "Data synthesis techniques may increase the size of the fine-tuning dataset to a maximum of 15k prompt-response pairs."
- **Tu veredicto:** RESPALDADO. Pone la condición ("Si Bedrock usa sus técnicas de síntesis de datos") (criterio del autor de C114, 7-dic-2026).

### D085 · sin-2 · línea 122 · model-distillation.html
- **Texto:** - Las técnicas de síntesis de datos pueden ampliar el conjunto de datos hasta un máximo de 15k pares prompt-respuesta. Las llamadas al maestro se cobran a la tarifa on-demand.
- **Revisor:** RESPALDADO
- **Frase de la página:** "Data synthesis techniques may increase the size of the fine-tuning dataset to a maximum of 15k prompt-response pairs."
- **Tu veredicto:** PARCIAL. El coste extra va sin la condición de las técnicas de síntesis de datos (criterio del autor de C114, 7-dic-2026).

### C043 · con-2 · línea 74 · model-access.html
- **Texto:** - La suscripción automática tarda "up to 15 minutes". Si faltaban permisos y luego se conceden, la suscripción puede tardar hasta 2 minutos más en completarse. Mientras tanto la API puede devolver `AccessDeniedException`.
- **Revisor:** RESPALDADO
- **Frase de la página:** "During this setup period (up to 15 minutes) ... After granting the necessary permissions, it may take up to 2 minutes for the subscription to complete."
- **Tu veredicto:** RESPALDADO. 15 min, 2 min y AccessDeniedException están en la página; «2 minutos más» no cambia el sentido (el autor, 7-dic-2026).

### C011 · con-2 · línea 24 · what-is-bedrock.html
- **Texto:** - Opciones de personalización que menciona: fine-tuning, continued pre-training y destilación. (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
- **Revisor:** RESPALDADO
- **Frase de la página:** "Amazon Bedrock model customization options including fine-tuning, continued pre-training, and distillation."
- **Tu veredicto:** PARCIAL. La frase solo está en el texto alternativo de una imagen, no en el texto de la página (el autor, 7-dic-2026; Claude se inclinaba por RESPALDADO porque la versión Markdown que leyó el agente sí la incluye).

### A079 · con-1 · línea 156 · model-distillation.html
- **Texto:** - Solo el cliente tiene acceso al modelo destilado. Bedrock no usa sus datos para entrenar modelos públicos.
- **Revisor:** RESPALDADO
- **Frase de la página:** "Only you can access the final distilled model. Amazon Bedrock doesn't use your data to train any other teacher or student model for public use."
- **Tu veredicto:** RESPALDADO. «Modelos públicos» vale como resumen de «teacher or student model for public use» (el autor, 7-dic-2026).

Preguntas iguales para todos: (a) «envía a otra región» (A052, B036, D055): ¿vale como resumen o es impreciso? (b) coste extra del modelo profesor (A078, B062, C114, D085): ¿falta la condición «solo si usa sus técnicas de síntesis de datos»? B062 sí la pone.

## 2. Muestra al azar de 10 datos que el revisor dio por buenos

Para saber si te puedes fiar de los «RESPALDADO». Elegidos al azar con semilla fija (6122026), así se puede repetir. Abre la página y busca el dato.

1. **C020** (con-2, línea 44, model-cards.html): - Claude 5.x: Fable, Mythos, Haiku 5.5, Sonnet 5.5, Opus 5.5, etc.
   - Frase que dio el revisor: "Claude 5.x: Claude Fable 5.2, Claude Mythos 5.2, Claude Haiku 5.5, Claude Sonnet 5.5, Claude Opus 5.5"
   - ¿Correcto? Sí.
2. **C162** (con-2, línea 300, evaluation.html): - Modelos fundacionales.
   - Frase que dio el revisor: "Foundation models"
   - ¿Correcto? Sí.
3. **A037** (con-1, línea 62, model-access.html): - Estados de `agreementAvailability`: AVAILABLE, PENDING, NOT_AVAILABLE, ERROR.
   - Frase que dio el revisor: "agreementAvailability returns a status of AVAILABLE if access exists, PENDING ..., NOT_AVAILABLE ..., or ERROR"
   - ¿Correcto? Sí.
4. **C127** (con-2, línea 243, guardrails.html): - Al crear un guardrail hay un borrador de trabajo que se puede ir modificando. Cuando está listo, se crea una versión.
   - Frase que dio el revisor: "When you create a guardrail, a working draft is automatically available for you to iteratively modify. ... you can create a version of the guardrail"
   - ¿Correcto? Sí.
5. **D100** (sin-2, línea 145, knowledge-base.html): - **Qué es:** Permiten añadir tu propia información a las aplicaciones mediante RAG (Retrieval Augmented Generation). Ante una consulta, la base de conocimiento busca en tus datos y usa lo que encuentra para mejorar la respuesta.
   - Frase que dio el revisor: "When a query is made, a knowledge base searches your data to find relevant information to answer the query."
   - ¿Correcto? Sí.
6. **B038** (sin-1, línea 73, cross-region-inference.html): - Global: enruta a cualquier región comercial y ahorra "Approximately 10%". En las SCP hay que permitir `"aws:RequestedRegion": "unspecified"`.
   - Frase que dio el revisor: "Approximately 10% savings ... Allow "aws:RequestedRegion": "unspecified""
   - ¿Correcto? Sí.
7. **B025** (sin-1, línea 50, inference.html): - El endpoint `bedrock-mantle` sirve las APIs Responses, Chat Completions y Messages. Permisos: `bedrock-mantle:CreateInference` y otros, o la política `AmazonBedrockMantleInferenceAccess`.
   - Frase que dio el revisor: "If your role has the AmazonBedrockMantleInferenceAccess AWS managed policy attached, you can skip this section."
   - ¿Correcto? Sí.
8. **C022** (con-2, línea 46, model-cards.html): - Claude 3 Haiku.
   - Frase que dio el revisor: "Claude 3.x: Claude 3 Haiku"
   - ¿Correcto? Sí.
9. **A003** (con-1, línea 11, what-is-bedrock.html): - Para aplicaciones nuevas se recomienda el endpoint `bedrock-runtime`. La guía rápida promete la primera llamada a la API "in under five minutes". (https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
   - Frase que dio el revisor: "write your first API call using Amazon Bedrock in under five minutes. For new applications, we recommend the bedrock-runtime endpoint."
   - ¿Correcto? Sí.
10. **B078** (sin-1, línea 139, knowledge-base.html): - **Qué es:** Permiten añadir información propia a las aplicaciones mediante RAG (Retrieval Augmented Generation). Ante una consulta, buscan en los datos del cliente la información relevante y la usan para mejorar la respuesta.
   - Frase que dio el revisor: "When a query is made, a knowledge base searches your data to find relevant information to answer the query."
   - ¿Correcto? Sí.


**Comprobación de la muestra (7-dic-2026):** la hizo Claude, a petición del autor, buscando con código cada frase en las páginas guardadas el 6-dic y leyendo el contexto. Los 10 son correctos: la frase está en la página y dice lo mismo que el dato. Ningún «RESPALDADO» de la muestra estaba mal.

**Recuento final tras las decisiones del autor:**

| | con-1 | con-2 | sin-1 | sin-2 |
|---|---|---|---|---|
| Respaldados | 111 | 164 | 95 | 105 |
| Parciales | 1 (A078) | 2 (C114, C011) | 0 | 1 (D085) |
| Contradicen la página | 0 | 0 | 1 (B009) | 0 |

## 3. Conclusión (la escribes tú cuando acabes)


En 4 tandas sobre 14 páginas de Amazon Bedrock, el agente con vigilantes y el agente sin ellos escribieron con la misma calidad: 0 páginas inventadas ni sin leer en ninguna, 1 dato erróneo sin vigilantes y unos pocos datos parciales en ambas. Los vigilantes no mejoraron lo que se escribe; lo que aportan es que garantizan por código que se leyeron todas las páginas obligatorias y que solo se cita lo leído, y lo dejan registrado. Sin ellos, eso hubo que reconstruirlo a mano desde la conversación. Para ver si los vigilantes cambian el resultado hace falta una prueba más dura: más páginas y un tema que haya cambiado después del entrenamiento del modelo.

*(Propuesta de Claude, aceptada tal cual por el autor el 7-dic-2026.)*
