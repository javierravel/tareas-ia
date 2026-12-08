GUIA = "https://javiautomates.gumroad.com/l/guia-gratis"
CURSO_N8N = "https://www.youtube.com/watch?v=lAOP_nrNvY4"
CANAL = "https://www.youtube.com/@javiautomates"

# Generado el 26/11/2026 desde el sitio publicado (13 artículos) + 5 nuevos. "video": None = sin video incrustado.
ARTICULOS = [
{
"slug": "informe-a-diapositivas-con-ia",
"num": 1,
"titulo": "Cómo convertir un informe en diapositivas con IA (en 5 minutos)",
"corto": "Informe → diapositivas",
"desc": "Subí tu informe a Claude con este prompt y obtené 8 diapositivas con título, 3 puntos, sugerencia de imagen y notas del orador. Prompt listo para copiar.",
"video": "eLruXOrt_3I",
"fecha": "2026-11-26",
"cuerpo": """
<p>Tenés el informe escrito, doce páginas, y te piden la presentación para el jueves. Pasar todo a diapositivas a mano lleva una tarde. Con IA lleva cinco minutos, y lo que te queda es revisar, no escribir.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>8 diapositivas, cada una con un título corto y 3 puntos.</li>
<li>Una sugerencia de imagen o gráfico para cada diapositiva.</li>
<li>Las notas del orador: lo que vas a decir, separado de lo que se ve en pantalla.</li>
<li>Una última diapositiva de "Próximos pasos".</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Abrí <a href="https://claude.ai" rel="nofollow">Claude</a> (sirve el plan gratis) y adjuntá el informe con el clip: Word, PDF o texto pegado.</li>
<li>Pegá el prompt de abajo y cambiá lo que está entre corchetes.</li>
<li>Leé la estructura que te propone. Si una diapositiva sobra o falta, pedíselo con una frase: "uní la 3 y la 4" o "agregá una de costos".</li>
<li>Pasá el resultado a PowerPoint, Google Slides o Keynote. Si usás Claude con creación de archivos activada, podés pedirle directamente el archivo .pptx.</li>
</ol>

{prompt}

<h2>El truco: pocas palabras en la pantalla</h2>
<p>El error más común en una presentación es copiar el informe en las diapositivas. Nadie lee un párrafo proyectado. Por eso el prompt limita el título a 6 palabras y pide 3 puntos cortos: todo lo demás va a las <strong>notas del orador</strong>, que vos ves y el público no.</p>

<h2>Antes de presentar, revisá esto</h2>
<ul>
<li><strong>Los números.</strong> Compará cada cifra con el informe original. La IA resume bien, pero un número mal copiado en una reunión cuesta caro.</li>
<li><strong>El público.</strong> No es lo mismo presentar a la dirección que al equipo. Cambiá [PÚBLICO] y el tono cambia solo.</li>
<li><strong>Datos sensibles.</strong> Si el informe tiene información confidencial de tu empresa, fijate qué permite tu organización antes de subirlo a cualquier IA.</li>
</ul>
<h2>¿Te dieron menos tiempo? Pedí solo 5</h2>
<p>Si la presentación es corta, pedile 5 diapositivas en vez de 8 y sumá una frase al final: <em>"Al final, decime qué dejaste afuera."</em> Así ves qué partes del informe no entraron y decidís vos si alguna tiene que volver.</p>
<p>Prompt corto: <em>"Convertí este informe en una presentación de 5 diapositivas. Cada una: un título de hasta 6 palabras y 3 puntos cortos. Todo lo que no entra en la pantalla, ponelo en las notas del orador de esa diapositiva. Al final, decime qué dejaste afuera."</em></p>

<p>En este video te lo muestro en 25 segundos: el informe de 12 páginas, las 5 diapositivas con título corto y 3 puntos, y el truco de mandar lo que no entra a las notas del orador.</p>
""",
"prompt": "Convertí este documento en una presentación de 8 diapositivas para [PÚBLICO]. Cada diapositiva: un título de máximo 6 palabras, 3 puntos cortos y una sugerencia de imagen o gráfico. La última: \"Próximos pasos\". Agregá notas del orador.",
"faq": [
("¿Sirve con ChatGPT o Gemini?", "Sí, el prompt funciona igual en cualquier asistente que acepte documentos. Yo lo uso con Claude porque respeta bien los límites de largo."),
("¿Puede hacer el archivo de PowerPoint directamente?", "Claude puede crear archivos .pptx si tenés activada la creación de archivos. Si no, copiá el texto a tu plantilla: lleva dos minutos."),
],
},
{
"slug": "plantillas-whatsapp-con-ia",
"num": 2,
"titulo": "6 plantillas de WhatsApp para tu negocio, hechas con IA en 2 minutos",
"corto": "Plantillas de WhatsApp",
"desc": "Bienvenida, confirmación de turno, recordatorio de pago, pago vencido, pedido de reseña y fuera de horario: el prompt para que la IA te las escriba y cómo guardarlas como respuestas rápidas.",
"video": "IcNH3mEdEoI",
"fecha": "2026-11-26",
"cuerpo": """
<p>Recordatorio de pago, confirmación de turno, bienvenida a un cliente nuevo. Si tenés un negocio, escribís esos mensajes todos los días, y casi siempre a mano. Hacelos una vez bien y reusalos.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>6 plantillas cortas (máximo 50 palabras) adaptadas a tu rubro.</li>
<li>Espacios para completar como [NOMBRE] y [FECHA].</li>
<li>Todas guardadas como respuestas rápidas: escribís una barra y aparecen.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Abrí Claude y pegá el prompt de abajo. Cambiá [A QUÉ TE DEDICÁS] por tu rubro con detalle: "peluquería en Palermo, turnos por WhatsApp" funciona mejor que "peluquería".</li>
<li>Leé las 6 plantillas y pedile cambios de tono si hace falta: "más cálido", "tuteo en vez de usted", "sin emojis".</li>
<li>En <strong>WhatsApp Business</strong>, entrá a Herramientas para la empresa → Respuestas rápidas y creá una por plantilla, con un atajo fácil (por ejemplo <code>/turno</code>, <code>/pago</code>).</li>
<li>Cuando escribas a un cliente, tipeá <code>/</code> y elegí la que necesitás. Completás el nombre y la fecha, y listo.</li>
</ol>

{prompt}

<h2>Cuidado con el recordatorio de pago</h2>
<p>Es el mensaje más delicado: si suena a reclamo, perdés al cliente. El prompt pide uno "amable" y otro de "pago vencido" por separado. Usá primero el amable, y el de vencido solo si no hubo respuesta.</p>

<h2>Si no usás WhatsApp Business</h2>
<p>En el WhatsApp común no hay respuestas rápidas. Guardá las plantillas en una nota fijada del celular, o pasate a WhatsApp Business: es gratis y podés usar el mismo número.</p>
""",
"prompt": "Mi negocio es [A QUÉ TE DEDICÁS]. Escribime plantillas cortas para WhatsApp de: bienvenida, confirmación de turno, recordatorio de pago amable, pago vencido, pedido de reseña y fuera de horario. Máximo 50 palabras, con [NOMBRE] y [FECHA].",
"faq": [
("¿Puedo pedirle más de 6?", "Sí. Agregá a la lista lo que te pidan seguido: presupuesto enviado, pedido listo para retirar, cambio de horario."),
("¿Se pueden mandar automáticamente?", "Las respuestas rápidas no se mandan solas: las elegís vos. Para envíos automáticos hace falta la API de WhatsApp Business, que es otro nivel."),
],
},
{
"slug": "manual-de-procedimientos-con-ia",
"num": 3,
"titulo": "Cómo escribir un manual de procedimientos con IA (aunque lo expliques desordenado)",
"corto": "Manual de la tarea que solo vos sabés",
"desc": "Contale a la IA cómo hacés una tarea, aunque sea desordenado, y te devuelve un manual con objetivo, pasos numerados, errores comunes y cómo saber que quedó bien.",
"video": "qNwSzF7oj5o",
"fecha": "2026-11-26",
"cuerpo": """
<p>En toda oficina hay una tarea que solo sabe hacer una persona. El día que esa persona falta o se va de vacaciones, la tarea se frena. Escribir el manual siempre queda para después, porque sentarse a redactar un procedimiento es aburrido. Con IA no tenés que redactar: alcanza con contarlo.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Un procedimiento para alguien que nunca hizo la tarea.</li>
<li>Objetivo, qué necesita antes de empezar y pasos numerados.</li>
<li>Los errores comunes y cómo saber que la tarea quedó bien.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Contá la tarea como se la contarías a un compañero nuevo. No importa el orden: podés grabar un audio, pasarlo a texto y pegarlo tal cual.</li>
<li>Pegá el prompt de abajo con tu explicación en lugar de [EXPLICACIÓN].</li>
<li>Respondé las preguntas que te haga. Esta es la clave: Claude detecta lo que falta (qué sistema usás, qué pasa si algo falla) y te lo pregunta antes de inventarlo.</li>
<li>Probalo: dale el manual a alguien que no sepa hacer la tarea y mirá dónde se traba. Ahí está lo que hay que agregar.</li>
</ol>

{prompt}

<h2>El truco es la última frase</h2>
<p>"Si falta información, haceme preguntas." Sin esa frase, la IA completa los huecos con suposiciones que suenan bien y no son tu procedimiento. Con esa frase, te pregunta. Funciona en cualquier prompt donde la IA tenga que documentar algo que solo vos sabés.</p>

<h2>Ideas de tareas para documentar</h2>
<ul>
<li>El cierre de mes o la carga de facturas.</li>
<li>Cómo dar de alta a un empleado o un cliente nuevo en los sistemas.</li>
<li>Qué hacer cuando falla la impresora, el proyector o el sistema de turnos.</li>
<li>El paso a paso de un trámite que hacés una vez por año y siempre te olvidás.</li>
</ul>
""",
"prompt": "Te explico cómo hago esta tarea: [EXPLICACIÓN]. Convertilo en un procedimiento paso a paso para alguien nuevo: objetivo, qué necesita antes de empezar, pasos numerados, errores comunes y cómo saber que quedó bien. Si falta información, haceme preguntas.",
"faq": [
("¿En qué formato lo guardo?", "Pedile a Claude el manual en formato de documento y guardalo donde tu equipo ya busca las cosas: una carpeta compartida, el Drive o la wiki de la empresa."),
("¿Y si la tarea tiene pantallas?", "Agregá capturas después de cada paso. Un procedimiento con imágenes se sigue el doble de rápido."),
],
},
{
"slug": "recordatorio-diario-telegram-n8n",
"num": 4,
"titulo": "Recordatorio diario en el celular con n8n y Telegram (gratis y sin programar)",
"corto": "Mensaje diario con n8n + Telegram",
"desc": "Armá un flujo de 3 nodos en n8n que todos los días a las 8 te manda por Telegram lo que no te podés olvidar. Paso a paso para principiantes, sin código.",
"video": "CAUNrU-WNZM",
"fecha": "2026-11-26",
"cuerpo": """
<p>Todos los días a las ocho, un mensaje en tu celular con lo que no te podés olvidar: tomar la pastilla, mandar el reporte, regar las plantas. Lo armás una vez con <strong>n8n</strong> y un bot de Telegram, y corre solo.</p>

<h2>Qué necesitás</h2>
<ul>
<li><strong>n8n</strong>: es gratis si lo instalás en tu computadora. También hay versión en la nube, que es paga después del período de prueba.</li>
<li><strong>Telegram</strong> en el celular.</li>
<li>10 minutos.</li>
</ul>

<h2>Paso 1: creá tu bot de Telegram</h2>
<ol>
<li>En Telegram buscá <strong>@BotFather</strong> (tiene tilde azul) y escribile <code>/newbot</code>.</li>
<li>Elegí un nombre y un usuario que termine en "bot". BotFather te da un <strong>token</strong>: es una contraseña, no la compartas.</li>
<li>Abrí tu bot nuevo y tocá <strong>Iniciar</strong>. Sin este paso no te puede escribir.</li>
<li>Buscá <strong>@userinfobot</strong>, escribile cualquier cosa y anotá tu <strong>Id</strong>: es tu Chat ID.</li>
</ol>

<h2>Paso 2: el flujo de 3 nodos</h2>
<ol>
<li><strong>Schedule Trigger</strong>: todos los días, a las 8:00.</li>
<li><strong>Telegram → Send a text message</strong>: en la credencial pegás el token; en Chat ID, tu número; en Text, tu recordatorio.</li>
<li>En Additional Fields, apagá <strong>Append n8n Attribution</strong> para que no aparezca la firma de n8n.</li>
</ol>
<p>Probalo con <strong>Execute workflow</strong>: el mensaje te llega en segundos. Después tocá <strong>Publish</strong>. Si no lo publicás, no corre solo: es el error más común.</p>

<h2>Errores comunes</h2>
<ul>
<li><strong>"chat not found" o "Forbidden"</strong>: no tocaste Iniciar en tu bot, o el Chat ID tiene un número de más o de menos.</li>
<li><strong>Se queda esperando y da error de conexión</strong>: algunas redes de oficina o de universidad bloquean Telegram. Probá desde otra red.</li>
<li><strong>No llega a la mañana siguiente</strong>: n8n tiene que estar prendido a esa hora. Si lo tenés en tu compu, la compu también.</li>
</ul>

<h2>Para ir más lejos</h2>
<p>Este flujo es el esqueleto de casi cualquier automatización: <strong>disparador, datos, acción</strong>. Agregá en el medio un nodo que busque datos (el clima, tus tareas del día, un precio) y el mensaje se arma solo. Lo explico completo en el <a href="https://www.youtube.com/watch?v=lAOP_nrNvY4">curso gratis de n8n desde cero</a>.</p>
""",
"prompt": "",
"faq": [
("¿n8n es gratis?", "La versión que se instala en tu computadora o en tu servidor es gratis. La versión en la nube tiene prueba gratis y después es paga."),
("¿Puedo usar WhatsApp en vez de Telegram?", "Se puede, pero WhatsApp pide una cuenta de empresa y aprobaciones. Telegram es gratis, se arma en un minuto y no pide nada."),
],
},
{
"slug": "formulario-que-llena-una-tabla-n8n",
"num": 5,
"titulo": "Formulario que llena una tabla solo, con aviso por Telegram (n8n, sin código)",
"corto": "Formulario que llena la planilla",
"desc": "Dejá de copiar pedidos a mano: con n8n armás un formulario que guarda cada respuesta en una tabla y te avisa por Telegram. Gratis y sin programar.",
"video": "57bTYyM3HlQ",
"fecha": "2026-11-26",
"cuerpo": """
<p>Cada pedido que te llega por mail o por mensaje lo copiás a mano en una planilla. Copiás el nombre, el producto, la fecha… y alguno se te pasa. Con <strong>n8n</strong> armás un formulario que guarda cada respuesta en una tabla y, además, te avisa cuando alguien lo completa.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Un formulario con link propio para mandarle a tus clientes.</li>
<li>Una tabla que se llena sola, una fila por respuesta.</li>
<li>Un aviso por Telegram cada vez que entra un pedido.</li>
</ul>

<h2>Paso 1: la tabla</h2>
<p>n8n trae sus propias tablas (<strong>Data tables</strong>), sin conectar Google ni otra cuenta. En la pantalla principal, entrá a Data tables → Create data table y creá las columnas que necesites: por ejemplo <code>fecha</code>, <code>nombre</code>, <code>contacto</code>, <code>pedido</code>.</p>

<h2>Paso 2: el flujo</h2>
<ol>
<li><strong>On form submission</strong> (Form Trigger): armás el formulario ahí mismo, campo por campo, con el mismo nombre que las columnas.</li>
<li><strong>Data table → Insert row</strong>: elegís tu tabla y arrastrás cada respuesta del formulario a su columna.</li>
<li><strong>Telegram → Send a text message</strong>: "Nuevo pedido de " y arrastrás el nombre y el pedido. (El bot se crea igual que en la <a href="recordatorio-diario-telegram-n8n.html">tarea #4</a>.)</li>
</ol>
<p>Probalo completando el formulario de prueba y fijate que aparezca la fila y llegue el aviso. Después tocá <strong>Publish</strong>: recién ahí el link de producción queda activo para tus clientes.</p>

<h2>Errores comunes</h2>
<ul>
<li><strong>Mandaste el link de prueba</strong>: el link "test" solo funciona mientras tenés el editor abierto. A los clientes se les manda el de producción, con el flujo publicado.</li>
<li><strong>Columnas vacías en la tabla</strong>: el nombre del campo del formulario no coincide con el que arrastraste. Revisá el nodo Insert row.</li>
<li><strong>El formulario no abre desde afuera</strong>: si n8n está en tu compu, el link solo funciona en tu red. Para recibir pedidos de clientes necesitás n8n en un servidor o en la nube.</li>
</ul>

<h2>Y después</h2>
<p>Con los pedidos en una tabla, podés pasársela a Claude a fin de mes y pedirle un resumen: cuántos pedidos, qué se vendió más, qué día de la semana entra más trabajo. Todo eso, sin haber copiado nada a mano.</p>
""",
"prompt": "",
"faq": [
("¿Puedo usar Google Sheets en vez de la tabla de n8n?", "Sí, con el nodo de Google Sheets. Necesita conectar tu cuenta de Google, que en el n8n instalado en tu compu lleva un par de pasos más. Para empezar, la tabla de n8n es más simple."),
("¿El formulario puede pedir archivos?", "Sí, el Form Trigger acepta campos de archivo. Guardalos en una carpeta o en tu Drive con otro nodo."),
],
},
{
"slug": "formulas-de-excel-con-ia",
"num": 6,
"titulo": "Cómo pedirle a la IA una fórmula de Excel en castellano (y que funcione)",
"corto": "Fórmulas de Excel con IA",
"desc": "Contale a Claude qué hay en cada columna y qué querés calcular: te da la fórmula en español lista para pegar y te la explica en una línea. Prompt para copiar.",
"video": "RiNdm6Krzr0",
"fecha": "2026-11-26",
"cuerpo": """
<p>Sabés lo que querés calcular ("las ventas de marzo, solo de Pérez"), pero no te acordás si era SUMAR.SI o SUMAR.SI.CONJUNTO, ni dónde iban las comillas. La IA lo resuelve si le explicás la planilla como se la explicarías a un compañero.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>La fórmula escrita en Excel en español (con punto y coma, no coma).</li>
<li>Una explicación de una línea, para que entiendas qué hace.</li>
<li>Si querés, una versión para Google Sheets.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Mirá tu planilla y anotá qué hay en cada columna: "A fecha, B vendedor, C monto".</li>
<li>Pegá el prompt de abajo en Claude y completá los corchetes.</li>
<li>Copiá la fórmula, pegala en la celda y compará el resultado con dos o tres filas hechas a mano.</li>
</ol>

{prompt}

<h2>Ejemplo real</h2>
<p>Para "las ventas de marzo de Pérez" con fecha en A, vendedor en B y monto en C, la respuesta es:</p>
<p><code>=SUMAR.SI.CONJUNTO(C:C;B:B;"Pérez";A:A;"&gt;="&amp;FECHA(2026;3;1);A:A;"&lt;"&amp;FECHA(2026;4;1))</code></p>
<p>Suma la columna C solo en las filas donde B dice Pérez y la fecha cae en marzo.</p>

<h2>Errores comunes</h2>
<ul>
<li><strong>#¿NOMBRE?</strong>: tu Excel está en inglés y la fórmula en español (o al revés). Decile a la IA en qué idioma está tu Excel.</li>
<li><strong>Da 0</strong>: las fechas están guardadas como texto. Pedile a la IA que te diga cómo convertirlas.</li>
<li><strong>Coma o punto y coma</strong>: en Excel en español se separa con punto y coma. Si te da error de fórmula, es lo primero que hay que mirar.</li>
</ul>
""",
"prompt": "Tengo una planilla: [QUÉ HAY EN CADA COLUMNA]. Dame la fórmula de Excel en español para [LO QUE NECESITÁS]. Explicámela en una línea.",
"faq": [
("¿Sirve para Google Sheets?", "Sí. Agregá al final del prompt 'para Google Sheets' y te la da con el formato correcto."),
("¿Tengo que subir la planilla?", "No hace falta. Con describir las columnas alcanza, y así no compartís datos de tu empresa."),
],
},
{
"slug": "resumir-mails-con-ia",
"num": 7,
"titulo": "Cómo resumir 40 mails sin leer en 5 renglones con IA",
"corto": "Resumir 40 mails",
"desc": "Volvés de vacaciones con la bandeja llena: pegá los mails en Claude y en un minuto sabés qué es urgente, qué ignorar y a quién contestar primero.",
"video": "Z9tomnpx1QE",
"fecha": "2026-11-26",
"cuerpo": """
<p>Volvés de vacaciones, o de un día de reuniones, y tenés 40 mails sin leer. Leerlos todos lleva una hora. Pedirle a la IA que te los ordene lleva un minuto, y después leés solo los que importan.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>5 renglones con lo importante.</li>
<li>Una ★ en lo que necesita respuesta hoy.</li>
<li>Qué podés ignorar o archivar sin abrir.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Seleccioná los mails sin leer y copialos. En Gmail o Outlook podés abrirlos en una sola vista, o reenviarte un resumen. Si son pocos, copiá asunto, remitente y primer párrafo de cada uno.</li>
<li>Pegá el prompt de abajo en Claude y después el texto.</li>
<li>Contestá primero los marcados con ★. El resto, cuando puedas.</li>
</ol>

{prompt}

<h2>Cuidado con la información sensible</h2>
<p>Antes de pegar mails de trabajo en una IA, fijate qué permite tu organización. Si hay datos de clientes o de salud, sacalos o usá la versión de IA que tu empresa aprobó.</p>

<h2>Variante para todos los días</h2>
<p>Si lo hacés cada mañana, guardá el prompt en un Proyecto de Claude con instrucciones fijas ("mis prioridades son: jefe, clientes, proveedores"). Así el resumen ya sale ordenado a tu manera.</p>
""",
"prompt": "Te pego mis mails sin leer. Resumilos en 5 renglones: qué es urgente, qué puedo ignorar y a quién contesto primero. Marcá con ★ lo que necesita respuesta hoy.",
"faq": [
("¿Puede leer mi Gmail directamente?", "Claude puede conectarse a Gmail con un conector, si tu cuenta lo permite. Si no, copiar y pegar funciona igual."),
("¿Y si son 200 mails?", "Hacelo por partes de 30 o 40, o pedile primero que los agrupe por remitente."),
],
},
{
"slug": "responder-cliente-enojado-con-ia",
"num": 8,
"titulo": "Cómo contestarle a un cliente enojado con ayuda de la IA (sin sonar a robot)",
"corto": "Cliente enojado",
"desc": "Disculpa, causa y solución con fecha: el prompt para que la IA te escriba una respuesta tranquila y humana, sin 'lamentamos los inconvenientes'.",
"video": "W5FF8xPJcc0",
"fecha": "2026-11-26",
"cuerpo": """
<p>Un cliente te escribe furioso, en mayúsculas, y tu primer impulso es contestarle igual. Ese mail que mandás en caliente casi siempre empeora las cosas. La IA te ayuda a escribir la respuesta que mandarías con la cabeza fría.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Una respuesta corta con tres partes: disculpa, causa y solución con fecha.</li>
<li>Sin frases de manual que enojan más.</li>
<li>Lista para mandar, después de que la revises.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Pegá el mail del cliente en Claude.</li>
<li>Decile qué podés ofrecer de verdad: una fecha, un reintegro, un descuento. Si no lo decís, la IA puede prometer cosas que no podés cumplir.</li>
<li>Usá el prompt de abajo y leé la respuesta en voz alta antes de mandarla.</li>
</ol>

{prompt}

<h2>Por qué funciona</h2>
<p>Un cliente enojado quiere tres cosas: que le den la razón en lo que tiene razón, entender qué pasó y saber cuándo se arregla. "Lamentamos los inconvenientes" no da ninguna de las tres. Una fecha concreta, sí.</p>

<h2>Antes de mandar</h2>
<ul>
<li>Revisá que la solución sea real y que la puedas cumplir.</li>
<li>Si el tema es legal o hay un reclamo formal, consultá antes con quien corresponda.</li>
</ul>
""",
"prompt": "Un cliente me escribió enojado (te lo pego). Puedo ofrecer [LO QUE PODÉS DAR]. Escribí una respuesta corta: disculpa, causa y solución con fecha. Sin frases de robot como 'lamentamos los inconvenientes'.",
"faq": [
("¿Le digo al cliente que lo escribió una IA?", "La respuesta es tuya: vos decidís qué ofrecer y la revisás. La IA te ayuda con la redacción, como un corrector."),
("¿Sirve para WhatsApp?", "Sí. Pedile 'versión corta para WhatsApp' y te la achica."),
],
},
{
"slug": "acta-de-reunion-desde-foto-del-pizarron",
"num": 9,
"titulo": "De la foto del pizarrón al acta de la reunión en 10 segundos (con IA)",
"corto": "Acta desde el pizarrón",
"desc": "Sacale una foto al pizarrón y la IA te arma el acta: decisiones, tareas, responsables y fechas. Y te marca lo que no se lee, en vez de inventarlo.",
"video": "qjGrpYJdLw8",
"fecha": "2026-11-26",
"cuerpo": """
<p>Terminó la reunión, nadie tomó notas y lo único que quedó es el pizarrón lleno de flechas. Antes de que alguien lo borre, sacale una foto: la IA lo convierte en un acta ordenada.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Una tabla con decisiones, tareas, quién y para cuándo.</li>
<li>Las dudas marcadas aparte: lo que no se lee bien no se inventa.</li>
<li>Un texto listo para mandar por mail al equipo.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Sacá la foto de frente, con buena luz y sin reflejos. Si el pizarrón es grande, sacá dos fotos.</li>
<li>Subí la foto a Claude (desde el celular funciona igual) y pegá el prompt de abajo.</li>
<li>Completá las dudas con lo que te acuerdes y mandá el acta antes de que termine el día.</li>
</ol>

{prompt}

<h2>El truco: que no invente</h2>
<p>La letra de pizarrón es difícil de leer, y una IA puede completar lo que no ve. Por eso el prompt termina con "si algo no se lee, marcalo como duda". Es mejor una celda que diga "no se lee" que una fecha inventada.</p>

<h2>Y después</h2>
<p>Pedile "escribí el mail para el equipo con esta acta" y tenés el resumen listo para mandar.</p>
""",
"prompt": "Esta es la foto del pizarrón de la reunión. Armá el acta en una tabla: decisiones, tareas, quién y para cuándo. Si algo no se lee, marcalo como duda: no inventes.",
"faq": [
("¿Funciona con notas en papel?", "Sí, con cualquier foto de texto escrito a mano, siempre que se lea razonablemente."),
("¿Y con la grabación de la reunión?", "También: si tenés la transcripción, pegala con el mismo prompt cambiando 'foto del pizarrón' por 'transcripción'."),
],
},
{
"slug": "nota-de-voz-a-mail-con-ia",
"num": 10,
"titulo": "Cómo convertir una nota de voz en un mail ordenado con IA (en 10 segundos)",
"corto": "Nota de voz → mail",
"desc": "Hablá 3 minutos como te salga y la IA te devuelve el mail: saludo, 3 puntos y qué necesitás que te respondan. Prompt listo para copiar.",
"video": "ed4q3JxeenY",
"fecha": "2026-11-26",
"cuerpo": """
<p>Hay días en que es más rápido explicar algo en voz alta que escribirlo. El problema es que un audio de 3 minutos no se puede mandar a tu jefa. La solución: grabalo igual y que la IA lo convierta en un mail.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Un mail con asunto, saludo y máximo 3 puntos.</li>
<li>Una pregunta final clara: qué necesitás que te respondan.</li>
<li>El tono que elijas: formal o cercano.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Grabá la nota de voz con el celular, sin preocuparte por el orden.</li>
<li>Subí el audio a Claude desde la app, o pegá la transcripción (el celular la hace solo en las notas de voz de WhatsApp o en el grabador).</li>
<li>Pegá el prompt de abajo con el destinatario y el tono.</li>
<li>Leelo una vez y mandalo.</li>
</ol>

{prompt}

<h2>El truco: a quién y en qué tono</h2>
<p>El mismo contenido se escribe distinto para tu jefa, para un cliente o para tu equipo. Si no lo decís, la IA elige un tono neutro que no le queda bien a nadie.</p>

<h2>Errores comunes</h2>
<ul>
<li><strong>El mail sale largo</strong>: pedile "máximo 80 palabras".</li>
<li><strong>Inventa detalles</strong>: si en el audio dijiste "el jueves o el viernes", que no ponga "el jueves". Pedile que deje entre corchetes lo que no está claro.</li>
</ul>
""",
"prompt": "Te paso una nota de voz. Convertila en un mail para [A QUIÉN], tono [FORMAL / CERCANO]: saludo, máximo 3 puntos y qué necesito que me respondan.",
"faq": [
("¿Claude entiende audios?", "En la app podés grabar o subir audio según tu plan y tu país. Si no te aparece la opción, pegá la transcripción: funciona igual."),
("¿Sirve para WhatsApp?", "Sí. Pedile 'versión corta para WhatsApp' al final."),
],
},
{
"slug": "mail-en-ingles-formal-con-ia",
"num": 11,
"titulo": "Cómo escribir un mail en inglés formal sin saber inglés (con IA)",
"corto": "Mail en inglés formal",
"desc": "Escribilo en castellano como te salga y la IA te lo pasa a inglés formal, listo para mandar, con la explicación de cada párrafo para que sepas qué mandás.",
"video": "iYWmEEstBNY",
"fecha": "2026-11-26",
"cuerpo": """
<p>Te piden un mail para alguien de afuera y tu inglés es el del colegio. Los traductores automáticos traducen palabra por palabra y el resultado suena raro. La IA hace otra cosa: reescribe el mensaje como lo escribiría alguien que trabaja en inglés.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>El mail en inglés formal, con saludo y cierre correctos.</li>
<li>La explicación en castellano de cada párrafo.</li>
<li>Si querés, una versión más corta o más cálida.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Escribí el mail en castellano, como te salga. No hace falta que esté prolijo.</li>
<li>Pegá el prompt de abajo con tu texto.</li>
<li>Leé la explicación en castellano: así sabés exactamente qué estás mandando.</li>
</ol>

{prompt}

<h2>El truco: que te lo explique</h2>
<p>Mandar algo que no entendés es arriesgado. Por eso el prompt pide la explicación de cada párrafo: si algo dice más (o menos) de lo que querías, lo ves antes de mandarlo.</p>

<h2>Antes de mandar</h2>
<ul>
<li>Revisá nombres, fechas y cifras.</li>
<li>Si es un tema legal o un contrato, que lo revise alguien que sepa inglés.</li>
</ul>
""",
"prompt": "Pasá este mail a inglés formal, listo para mandar: [TU TEXTO EN CASTELLANO]. Después explicame en castellano qué dice cada párrafo.",
"faq": [
("¿Y para contestar un mail en inglés?", "Pegá el mail que recibiste y pedile: 'explicámelo en castellano y ayudame a contestar'."),
("¿Funciona para otros idiomas?", "Sí: cambiá 'inglés' por el idioma que necesites."),
],
},
{
"slug": "planificar-la-semana-con-ia",
"num": 12,
"titulo": "Cómo planificar la semana con IA: 22 tareas y 5 días",
"corto": "Planificar la semana",
"desc": "Pasale a la IA tus tareas pendientes y tu agenda: te arma la semana día por día, con lo urgente primero y huecos para lo importante. Prompt para copiar.",
"video": "tWS5CF8Lc7Q",
"fecha": "2026-11-26",
"cuerpo": """
<p>Lunes a la mañana: 22 cosas pendientes, reuniones por todos lados y ninguna idea de por dónde empezar. La IA no hace las tareas por vos, pero te ordena la semana en dos minutos.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Un plan de lunes a viernes, con las tareas repartidas.</li>
<li>Lo urgente al principio de la semana.</li>
<li>Bloques libres para lo importante que nunca es urgente.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Hacé la lista de pendientes, una por línea. Si sabés la fecha límite, ponela al lado.</li>
<li>Copiá tu agenda de la semana (o una captura del calendario).</li>
<li>Pegá todo en Claude con el prompt de abajo.</li>
<li>Pasá los bloques a tu calendario.</li>
</ol>

{prompt}

<h2>El truco: horas reales, no ideales</h2>
<p>Si le decís que tenés 8 horas libres por día, te va a armar un plan imposible. Contá las horas que de verdad te quedan entre reuniones, mails e interrupciones. Un plan más corto que se cumple vale más que uno perfecto que no.</p>

<h2>Y el viernes</h2>
<p>Pegale lo que quedó sin hacer y pedile: "pasalo a la semana que viene y decime qué conviene delegar".</p>
""",
"prompt": "Estas son mis tareas pendientes y mi agenda de la semana. Tengo [X] horas libres reales por día. Armá un plan día por día: lo urgente primero y bloques para lo importante.",
"faq": [
("¿Puede ponerlo en mi calendario?", "Si conectás Google Calendar a Claude, puede crear los eventos. Si no, copiás los bloques a mano."),
("¿Sirve para estudiar?", "Sí: cambiá 'tareas' por 'temas' y 'agenda' por 'fechas de examen'."),
],
},
{
"slug": "tareas-programadas-con-ia",
"num": 13,
"titulo": "Tareas programadas con IA: mis 3 «empleados» de 200 dólares por mes",
"corto": "Tareas programadas con IA",
"desc": "Pago 200 dólares por mes de IA y lo anoto como sueldos: tres tareas programadas que trabajan solas a las 03:47, 07:41 y 23:13. Cómo armar la tuya, sin programar.",
"video": "6xzHuoeCBUM",
"fecha": "2026-11-26",
"cuerpo": """
<p>Pago 200 dólares por mes de inteligencia artificial. En mis cuentas no lo anoto como software: lo anoto como sueldos. Porque no es una app que abro cuando me acuerdo, son tareas que corren solas a una hora fija, todos los días, y me dejan el trabajo hecho para que yo solo lo revise.</p>

<h2>Mis 3 «empleados»</h2>
<ul>
<li><b>Radar (03:47):</b> busca los videos que están rindiendo muy por encima de lo normal en mi nicho y me deja un resumen con el gancho, la estructura y una idea propia para cada uno.</li>
<li><b>Novedades (07:41):</b> junta las novedades de IA del día y escribe el guion de un video corto, que queda programado para la tarde.</li>
<li><b>Turno noche (23:13):</b> programa los videos de mi otro canal y fija los comentarios.</li>
</ul>
<p>Ninguno publica nada por su cuenta sin que quede registrado: todo queda programado o anotado para que yo lo apruebe.</p>

<h2>Cómo armar la tuya, paso a paso</h2>
<ol>
<li>Elegí una tarea que hacés todos los días igual (revisar algo, juntar datos, mandar un resumen).</li>
<li>Escribila como si se la explicaras a alguien nuevo: qué mira, qué hace y dónde deja el resultado.</li>
<li>Pegá el prompt de abajo en Claude con tu hora y tu tarea.</li>
<li>Probala una vez a mano antes de dejarla programada.</li>
</ol>

{prompt}

<h2>El truco: que te deje el trabajo para aprobar</h2>
<p>La tarea programada no tiene que decidir por vos. Pedile que deje el resultado en un lugar fijo (un documento, una lista, un borrador) y que te avise. Vos aprobás en dos minutos lo que antes te llevaba una hora.</p>

<h2>Antes de pagar</h2>
<p>No hace falta empezar con 200 dólares. Arrancá con una sola tarea y la herramienta más barata que te sirva; si te ahorra tiempo de verdad, recién ahí sumá la segunda.</p>""",
"prompt": "Quiero que una tarea se haga sola todos los días a las [HORA]: [QUÉ TIENE QUE HACER]. Decime qué herramienta usar y armame el paso a paso, sin programar.",
"faq": [
("¿Necesito saber programar?", "No. Hoy varias herramientas (Claude, n8n, Zapier) dejan programar tareas a una hora fija con instrucciones en castellano."),
("¿Qué pasa si se equivoca?", "Por eso conviene que deje todo para aprobar y no publique ni mande nada solo hasta que confíes en el resultado."),
],
},
{
"slug": "resumir-pdf-largo-con-ia",
"num": 14,
"titulo": "Cómo resumir un PDF largo con IA: 80 páginas en una carilla",
"corto": "Resumir un PDF largo",
"desc": "Subí el PDF a la IA y pedile un resumen de una carilla con las decisiones, los números y lo que te toca a vos. Con el prompt para copiar y cómo chequear que no invente.",
"video": "jv9PWLL8h_s",
"fecha": "2026-11-26",
"cuerpo": """
<p>Te mandan un informe de 80 páginas y te piden "una opinión para mañana". Leerlo entero te lleva la tarde. La IA lo lee en un minuto y te deja una carilla con lo que importa, y vos usás tu tiempo en pensar, no en subrayar.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Un resumen de una carilla, en castellano simple.</li>
<li>Las decisiones, fechas y números importantes, cada uno con la página donde aparece.</li>
<li>Una lista corta de lo que te toca hacer a vos (o a tu área).</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Abrí Claude y adjuntá el PDF con el clip. Si es un PDF escaneado (una foto de papel), igual funciona, pero revisá más los números.</li>
<li>Pegá el prompt de abajo y completá para quién es el resumen.</li>
<li>Leé el resumen y abrí el PDF en dos o tres de las páginas que te cita, para confirmar.</li>
<li>Si algo no queda claro, preguntale ahí mismo: "¿qué dice exactamente la página 34 sobre el presupuesto?".</li>
</ol>

{prompt}

<h2>El truco: pedile las páginas</h2>
<p>Pedir el número de página de cada dato cambia todo. Te deja comprobar en segundos lo importante y, si la IA no encuentra dónde lo dice, es señal de que lo dedujo y no está en el documento.</p>

<h2>Errores comunes</h2>
<ul>
<li><b>Pedir "un resumen" a secas.</b> Te devuelve un índice comentado. Decile para quién es y qué decisión tiene que tomar esa persona.</li>
<li><b>Creerle los números sin mirar.</b> Los montos y porcentajes, chequealos siempre en el original antes de reenviarlos.</li>
<li><b>Subir documentos confidenciales sin preguntar.</b> Si es un contrato o datos de personas, fijate primero qué permite tu empresa.</li>
</ul>

<p>En este video te lo muestro en 25 segundos: el informe de 80 páginas, la carilla que te devuelve y el truco de pedirle la página de cada dato.</p>
""",
"prompt": "Te adjunto un PDF de [N] páginas. Resumilo en una carilla para [quién lo va a leer], que tiene que decidir [qué decisión]. Incluí: de qué se trata en 3 renglones, las decisiones y fechas importantes, los números clave y qué nos toca hacer a nosotros. Al lado de cada dato poné la página. Si algo no está en el documento, no lo inventes: decime que no aparece.",
"faq": [
("¿Hay un límite de páginas?", "Depende de la herramienta y del plan. Si el PDF es muy largo y te da error, partilo en dos o tres partes y pedile un resumen de cada una, y después uno final."),
("¿Sirve para PDFs en inglés?", "Sí. Pedile que el resumen te lo haga en castellano, y que deje en inglés los términos técnicos para que los puedas buscar en el original."),
],
},
{
"slug": "planilla-de-gastos-desde-tickets-con-ia",
"num": 15,
"titulo": "Planilla de gastos desde fotos de tickets con IA (sin tipear nada)",
"corto": "Gastos desde tickets",
"desc": "Sacale foto a los tickets y la IA te arma la tabla de gastos con fecha, comercio, categoría e importe, lista para pegar en Excel o Google Sheets. Prompt para copiar.",
"video": "PZ49-3K7LLs",
"fecha": "2026-11-26",
"cuerpo": """
<p>Fin de mes, rendición de gastos, y una pila de tickets arrugados en el cajón. Tipearlos uno por uno es la tarea más aburrida de la oficina. Con la IA alcanza con sacarles foto.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Una tabla con una fila por ticket: fecha, comercio, categoría, importe y moneda.</li>
<li>El total por categoría.</li>
<li>Una lista de los tickets que no se leían bien, para revisarlos a mano.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Poné los tickets sobre una mesa con buena luz y sacales foto. Podés poner varios en una misma foto si no se tapan.</li>
<li>Subí las fotos a Claude (o a la IA que uses) y pegá el prompt de abajo con tus categorías.</li>
<li>Copiá la tabla y pegala en Excel o Google Sheets: cada columna cae en su lugar.</li>
<li>Hacé la suma con una fórmula de la planilla, no con la del chat.</li>
</ol>

{prompt}

<h2>El truco: que te marque lo dudoso</h2>
<p>Los tickets térmicos se borran y la IA puede leer un 3 como un 8. Por eso el prompt le pide una columna "¿seguro?" con un "revisar" cuando no lee bien. Así mirás a mano solo esos dos o tres, y no los treinta.</p>

<h2>Cuidado</h2>
<ul>
<li><b>El total, en la planilla.</b> Pedile la tabla, pero que la cuenta final la haga una fórmula (=SUMA). Es más fácil de revisar y de auditar.</li>
<li><b>Guardá los originales.</b> Para una rendición oficial o para impuestos, la foto no reemplaza al comprobante que te pidan.</li>
<li><b>Datos personales.</b> Si en el ticket aparece tu número de documento o el de tu tarjeta, tapalo antes de sacar la foto.</li>
</ul>

<p>En este video te muestro una tarea parecida: pasar la foto del pizarrón a un acta ordenada. La idea es la misma: foto, prompt y listo.</p>
""",
"prompt": "Te paso fotos de tickets de gastos. Armame una tabla con estas columnas: fecha, comercio, categoría, importe, moneda y ¿seguro?. Usá solo estas categorías: [viáticos, comida, transporte, insumos, otros]. Si no leés bien un dato, escribí 'revisar' en la última columna y no lo adivines. Al final dame el total por categoría.",
"faq": [
("¿Lee tickets escritos a mano?", "Muchas veces sí, si la letra se entiende. Igual son los que más conviene revisar: pedile que los marque con 'revisar'."),
("¿Me puede dar directamente el archivo de Excel?", "Claude puede generar un archivo para descargar, pero copiar la tabla y pegarla en tu planilla de siempre suele ser más rápido y te deja usar tu formato de rendición."),
],
},
{
"slug": "preparar-reunion-dificil-con-el-jefe-con-ia",
"num": 16,
"titulo": "Cómo preparar una reunión difícil con tu jefe usando IA",
"corto": "Reunión difícil con el jefe",
"desc": "Pedir un aumento, decir que no llegás con un proyecto o plantear un problema: la IA te ayuda a ordenar los argumentos y a ensayar las preguntas incómodas antes de entrar. Prompt para copiar.",
"video": "O4tIM6bUGi4",
"fecha": "2026-11-26",
"cuerpo": """
<p>Tenés que pedirle a tu jefe algo incómodo: más tiempo para un proyecto, un cambio de tareas, una revisión de sueldo. Lo pensás toda la semana y, cuando entrás, te olvidás de la mitad. La IA no va a la reunión por vos, pero te deja entrar preparado.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Tu pedido en una sola frase clara.</li>
<li>Tres argumentos ordenados, con hechos concretos.</li>
<li>Las cinco preguntas o objeciones más probables, con una respuesta para cada una.</li>
<li>Un ensayo: la IA hace de tu jefe y vos practicás.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Escribí en un borrador qué querés pedir y por qué, sin ordenar nada. Sumá hechos: fechas, resultados, cuánto trabajo tenés.</li>
<li>Pegalo en Claude con el prompt de abajo.</li>
<li>Cuando te devuelva el plan, escribile: "Ahora hacé de mi jefe. Haceme las preguntas de a una y esperá mi respuesta".</li>
<li>Al final pedile una devolución: qué respuesta tuya sonó débil y cómo decirla mejor.</li>
</ol>

{prompt}

<h2>El truco: ensayá la peor respuesta</h2>
<p>Pedile que el jefe del ensayo sea duro y te diga que no. Si ya practicaste qué contestar a un "no hay presupuesto" o a un "ahora no es el momento", en la reunión real no te agarra desprevenido.</p>

<h2>Cuidado</h2>
<ul>
<li><b>No le leas un guion.</b> Usá lo que preparaste como puntos de apoyo, no como un texto para recitar.</li>
<li><b>Los hechos los ponés vos.</b> La IA ordena y redacta, pero no conoce tu empresa: no le pidas que invente logros o números.</li>
<li><b>Cuidá los datos de otros.</b> Si hablás de compañeros, no hace falta poner nombres.</li>
</ul>

<p>En este video te muestro esta misma tarea: le contás a Claude qué querés pedir, te arma el pedido, los tres argumentos y las cinco objeciones, y después hace de tu jefe para que ensayes.</p>
""",
"prompt": "Tengo una reunión con mi jefe para [lo que quiero pedir o plantear]. Contexto: [situación, fechas, resultados concretos]. Armame: mi pedido en una frase, tres argumentos ordenados con hechos, y las cinco objeciones más probables de mi jefe con una respuesta corta para cada una. Tono: respetuoso y firme, sin sonar a reclamo.",
"faq": [
("¿Sirve para una entrevista de trabajo?", "Sí. Cambiá 'mi jefe' por 'el entrevistador' y pegale la descripción del puesto: te arma las preguntas probables y podés ensayarlas igual."),
("¿Y si la reunión es por mail?", "Pedile que, con los mismos argumentos, te escriba un mail corto. Leelo en voz alta antes de mandarlo: si no suena a vos, cambiale las palabras."),
],
},
{
"slug": "descripcion-de-puesto-con-ia",
"num": 17,
"titulo": "Cómo escribir una descripción de puesto con IA en 5 minutos",
"corto": "Descripción de puesto",
"desc": "Contale a la IA qué hace la persona en el día a día y te escribe la descripción del puesto: tareas, requisitos, lo deseable y el aviso para publicar. Prompt para copiar.",
"video": "_jGxsG1_zCY",
"fecha": "2026-11-26",
"cuerpo": """
<p>Se va alguien del equipo, o entra presupuesto para una persona nueva, y te piden "pasame la descripción del puesto para Recursos Humanos". Empezar de cero en una hoja en blanco cuesta. Contarle a la IA qué hace esa persona, no.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Una descripción del puesto con objetivo, tareas principales, requisitos y lo deseable.</li>
<li>Una versión corta para publicar como aviso.</li>
<li>Tres preguntas para la entrevista, pensadas para ese puesto.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Anotá, como te salga, qué hace la persona en una semana normal: tareas, con quién trabaja, qué herramientas usa.</li>
<li>Separá lo que tiene que saber sí o sí de lo que estaría bueno que sepa.</li>
<li>Pegá todo en Claude con el prompt de abajo.</li>
<li>Pasáselo a alguien que hace ese trabajo hoy y preguntale qué falta.</li>
</ol>

{prompt}

<h2>El truco: tareas reales, no adjetivos</h2>
<p>"Proactivo, dinámico y con ganas de crecer" no le dice nada a nadie. Pedile que cada tarea empiece con un verbo y sea algo que se pueda ver: "atender 20 consultas por día por mail", "cerrar la caja del mes". Así el aviso atrae a la gente correcta.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Requisitos que discriminan.</b> Edad, género, estado civil o "buena presencia" no van. El prompt ya se lo pide, pero revisalo igual.</li>
<li><b>No inflar requisitos.</b> Si pedís cinco años de experiencia para un puesto inicial, no se postula nadie. Dejá como obligatorio solo lo indispensable.</li>
<li><b>Revisión final de RR. HH.</b> Cada empresa tiene su formato y sus reglas: usá el texto de la IA como borrador.</li>
</ul>

<h2>Segundo pedido: que tache lo que sobra</h2>
<p>Con el aviso armado, pedile: "Revisá los requisitos de este aviso y tachá los que no son imprescindibles para hacer bien las tareas. Explicame por qué sacaste cada uno. No inventes beneficios que no te di." Así no espantás a buenos candidatos por un requisito de más, y lo que ofrece la empresa sale de lo que vos le pasaste, no de su imaginación.</p>

<p>En este video te muestro esta misma tarea: la descripción vieja de seis años, las notas que le pegás a Claude, el aviso con cinco tareas reales y cuatro requisitos, y el truco de pedirle que tache lo que no es imprescindible.</p>
""",
"prompt": "Escribí la descripción del puesto de [nombre del puesto] en [tipo de empresa]. Esto es lo que hace en una semana normal: [tareas]. Indispensable: [lo que tiene que saber]. Deseable: [lo que suma]. Incluí: objetivo del puesto en 2 renglones, tareas principales que empiecen con un verbo, requisitos, deseables, una versión corta para publicar y 3 preguntas para la entrevista. No incluyas requisitos de edad, género ni estado civil.",
"faq": [
("¿Puedo usarla para actualizar mi propio puesto?", "Sí, y conviene: muchas veces la descripción oficial quedó vieja. Pegale lo que hacés hoy y comparala con la que figura."),
("¿La puedo pedir en inglés?", "Sí: pedile la misma descripción en inglés al final. Si la vas a publicar, que la revise alguien que maneje bien el idioma."),
],
},
{
"slug": "presupuesto-desde-lista-de-precios-con-ia",
"num": 18,
"titulo": "Cómo armar un presupuesto desde una lista de precios con IA",
"corto": "Presupuesto desde una lista de precios",
"desc": "Pegale a la IA tu lista de precios y el pedido del cliente: te arma el presupuesto con cantidades, subtotales y condiciones, listo para mandar. Con cómo chequear las cuentas.",
"video": "0BUKGR9WPy8",
"fecha": "2026-11-26",
"cuerpo": """
<p>Un cliente te pide "pasame precio por esto, esto y aquello" y vos tenés la lista de precios en una planilla de 300 renglones. Buscar cada producto, multiplicar y armar el documento lleva media hora. La IA lo arma en dos minutos, y vos solo revisás.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Un presupuesto con cada producto, cantidad, precio unitario y subtotal.</li>
<li>El total, con el descuento o el impuesto que corresponda.</li>
<li>Las condiciones: validez, forma de pago y plazo de entrega.</li>
<li>Una lista de lo que el cliente pidió y no está en tu lista de precios.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Exportá o copiá la lista de precios (de Excel, Google Sheets o un PDF) y pegala en Claude.</li>
<li>Pegá el pedido del cliente tal como te llegó: mail, WhatsApp o nota.</li>
<li>Usá el prompt de abajo con tus condiciones de siempre.</li>
<li>Pasá el resultado a tu planilla o plantilla de presupuesto y dejá que las fórmulas hagan las cuentas.</li>
</ol>

{prompt}

<h2>El truco: que no adivine productos</h2>
<p>El cliente escribe "cable largo" y en tu lista hay cuatro cables. Si no se lo pedís, la IA elige uno. Con el prompt de abajo, cuando hay dudas te pregunta o lo pone en la lista de "a confirmar", y vos decidís.</p>

<h2>Errores comunes</h2>
<ul>
<li><b>Mandar el presupuesto sin revisar las cuentas.</b> La IA puede equivocarse al multiplicar. Antes de enviarlo, pasá las cantidades y precios a la planilla y que la fórmula calcule el total.</li>
<li><b>Lista de precios vieja.</b> Si actualizaste precios, pegá la lista nueva cada vez: no confíes en la que le pasaste la semana pasada.</li>
<li><b>Olvidar la validez.</b> Con precios que cambian seguido, poné siempre hasta qué fecha vale el presupuesto.</li>
</ul>

<p>En este video te muestro una tarea parecida: pedirle a la IA la fórmula de Excel en castellano. Te sirve para que la planilla haga las cuentas del presupuesto.</p>
""",
"prompt": "Te paso mi lista de precios y el pedido de un cliente. Armá un presupuesto con: producto, cantidad, precio unitario y subtotal, y el total con [descuento o impuesto]. Condiciones: validez [X días], pago [forma de pago], entrega [plazo]. Usá solo productos que estén en la lista: si algo del pedido no está o hay más de una opción, no elijas vos, ponelo aparte en 'a confirmar'.",
"faq": [
("¿Puede leer la lista de precios en PDF?", "Sí, si el PDF tiene el texto (no es una foto). Si es una lista muy larga, pegale solo la parte de los productos del pedido para que no se mezcle."),
("¿Me lo deja con mi logo?", "El chat te da el texto y la tabla. Para el logo y el formato, pegalo en tu plantilla de siempre de Word, Google Docs o Excel."),
],
},
{
"slug": "grafico-desde-excel-con-ia",
"num": 19,
"titulo": "Cómo hacer un gráfico desde tu Excel con IA (para la reunión, en minutos)",
"corto": "Gráfico desde el Excel para la reunión",
"desc": "Pasale tu planilla de ventas a la IA y te arma el gráfico de ventas por mes, con el mejor mes marcado y la frase para la diapositiva. Con cómo chequear que los números estén bien.",
"video": "5-OjPDoiyfE",
"fecha": "2026-11-27",
"cuerpo": """
<p>Tenés una planilla con 300 filas de ventas y tu jefe quiere "un gráfico para la reunión". Armar la tabla dinámica, elegir el tipo de gráfico y pensar qué decir lleva un rato. La IA lo hace en un par de minutos, y vos solo revisás.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Las ventas sumadas por mes (o por vendedor, o por producto: lo que pidas).</li>
<li>Un gráfico de barras con el mejor mes marcado.</li>
<li>Una frase con la conclusión, lista para poner en la diapositiva.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Subí el archivo de Excel (o el CSV) a Claude. Si la planilla tiene datos sensibles, borrá antes las columnas que no hacen falta (nombres de clientes, por ejemplo).</li>
<li>Usá el prompt de abajo. Si querés otro corte, cambiá "por mes" por "por vendedor" o "por producto".</li>
<li>Descargá el gráfico como imagen o pedile la tabla resumida para armar el gráfico en tu Excel o en tus diapositivas.</li>
<li>Chequeá un total a mano antes de presentarlo (ver abajo).</li>
</ol>

{prompt}

<h2>El truco: pedile la conclusión, no solo el dibujo</h2>
<p>Un gráfico solo no dice nada en una reunión. Si le pedís también "qué tengo que contar", te devuelve la frase (por ejemplo, cuál fue el mejor mes y cuánto creció contra el primero) y llegás con el mensaje armado.</p>

<h2>Errores comunes</h2>
<ul>
<li><b>Presentar sin chequear.</b> Elegí un mes y sumalo vos en Excel con =SUMA o un filtro: si coincide con lo que dice la IA, vas tranquilo.</li>
<li><b>Fechas mal leídas.</b> Si tu planilla usa día/mes y la IA lo toma como mes/día, los meses salen cambiados. Decile el formato de fecha en el prompt.</li>
<li><b>Filas de totales dentro de los datos.</b> Si la planilla ya tiene una fila de "Total", sacala o avisale: si no, la suma sale duplicada.</li>
</ul>
""",
"prompt": "Te paso mi planilla de ventas (Excel). Las fechas están en formato [día/mes/año]. Armá un gráfico de barras de ventas por mes, marcá el mejor mes y decime en una frase qué conclusión tengo que contar en la reunión. Mostrame también la tabla con el total de cada mes para que pueda chequearla.",
"faq": [
("¿Necesito saber hacer tablas dinámicas?", "No. Le subís el archivo y le pedís el resumen en castellano. Si después querés el gráfico dentro de tu Excel, pedile la tabla resumida y la pegás."),
("¿Sirve con Google Sheets?", "Sí: descargá la hoja como Excel o CSV (Archivo → Descargar) y subí ese archivo."),
],
},
{
"slug": "radar-de-videos-virales-con-ia",
"num": 20,
"titulo": "Cómo armar un radar de videos virales con IA (que trabaja de madrugada)",
"corto": "Radar de videos virales de tu nicho",
"desc": "Una tarea programada que revisa a los creadores que seguís, se queda con los videos que hicieron más de 3 veces su promedio y te deja el gancho, la estructura y por qué pegaron.",
"video": "jhnApROIre8",
"fecha": "2026-11-27",
"cuerpo": """
<p>Si hacés videos, mirar todos los días qué está funcionando en tu nicho te come una hora. Yo tengo una tarea programada que lo hace sola antes de las 4 de la mañana: revisa a los creadores que sigo y me deja un reporte. Esta semana encontró un video que hizo 713 veces el promedio de su creador.</p>

<h2>Qué hace el radar</h2>
<ul>
<li>Revisa los últimos videos de una lista de cuentas que vos elegís.</li>
<li>Compara las vistas de cada video con el promedio (la mediana) de ese creador.</li>
<li>Se queda solo con los que hicieron 3 veces o más su promedio (y un mínimo de vistas, para no perseguir ruido).</li>
<li>De cada uno anota la primera frase literal, la estructura en 5 pasos, por qué cree que funcionó y una idea para tu canal.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Hacé la lista: 10 a 20 cuentas de tu nicho, en una sola red para empezar.</li>
<li>Elegí la hora. De madrugada está bien: a la mañana ya tenés el reporte.</li>
<li>Usá el prompt de abajo en una tarea programada (en Claude, \"Scheduled tasks\"; también sirve cualquier herramienta que corra un prompt todos los días).</li>
<li>Leé el reporte y quedate con una idea por día. Una sola.</li>
</ol>

{prompt}

<h2>El truco: comparar contra el promedio del creador, no contra las vistas</h2>
<p>Un video con 50.000 vistas de una cuenta que siempre hace 50.000 no te dice nada. Uno con 20.000 de una cuenta que hace 2.000 sí: ese formato funcionó por algo. Por eso el filtro es \"3 veces su promedio\" y no \"más de X vistas\".</p>

<h2>Errores comunes</h2>
<ul>
<li><b>Copiar el video.</b> El radar sirve para entender el formato (el gancho, el ritmo, el cierre). Los personajes, los textos y las ideas de otros no se copian: lo contás con tus datos.</li>
<li><b>Seguir demasiadas cuentas.</b> Con 50 cuentas el reporte se vuelve largo y no lo leés. Empezá con pocas.</li>
<li><b>Creerle todos los números.</b> Si algo te sorprende, abrí el video y chequealo antes de usarlo.</li>
</ul>
""",
"prompt": "Todos los días a las [HORA], revisá los últimos videos de estas cuentas: [LISTA]. Decime cuáles hicieron más de 3 veces su promedio de vistas y, de cada uno, la primera frase, la estructura en 5 pasos y por qué creés que funcionó.",
"faq": [
("¿Necesito programar?", "No. Es un prompt en una tarea programada. Si la herramienta no puede entrar a una red social, pegale vos los links de la semana y pedile el mismo análisis."),
("¿Cada cuánto conviene correrlo?", "Una vez por día alcanza. Más seguido solo te trae los mismos videos."),
],
},
{
"slug": "sitio-gratis-en-github-pages-con-ia",
"num": 21,
"titulo": "Cómo armar un sitio gratis con IA en GitHub Pages (sin saber programar)",
"corto": "Un sitio gratis en GitHub Pages",
"desc": "Este mismo sitio lo armó Claude: 21 tareas, cada una con su prompt y su video, publicado en GitHub Pages sin pagar hosting. El paso a paso y el prompt para hacer el tuyo.",
"video": "-kwpGYJM2C0",
"fecha": "2026-11-28",
"cuerpo": """
<p>Este sitio que estás leyendo lo armó Claude. Tiene 21 tareas de IA, cada una con el problema, el prompt para copiar y el video donde la muestro, y el hosting me sale cero dólares: está publicado en GitHub Pages, que es gratis para sitios públicos.</p>

<h2>Qué necesitás</h2>
<ul>
<li>Una cuenta gratis de GitHub.</li>
<li>Claude (o la IA que uses) para que escriba las páginas.</li>
<li>El contenido: una lista de lo que querés publicar (recetas, servicios, tutoriales, tus videos).</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Pegá el prompt de abajo cambiando [TEMA] por lo tuyo. Pedile que te arme las páginas en HTML simple, sin nada que instalar.</li>
<li>Creá un repositorio público en GitHub y subí los archivos (se pueden arrastrar desde el navegador con \"Add file → Upload files\").</li>
<li>En el repositorio, entrá a Settings → Pages, elegí la rama main y guardá. En un par de minutos tenés la dirección usuario.github.io/nombre-del-repo.</li>
<li>Para sumar una página nueva, pedile a Claude solo esa página y la subís igual. Yo tengo una tarea programada que, cuando sale un video nuevo, le agrega su página; yo reviso y apruebo.</li>
</ol>

{prompt}

<h2>El truco: una plantilla y una lista</h2>
<p>Pedile primero una sola página de ejemplo y corregila hasta que te guste. Después pedile que use esa misma plantilla para cada elemento de tu lista. Así todas las páginas quedan iguales y agregar una nueva es un pedido de una línea.</p>

<h2>Errores comunes</h2>
<ul>
<li><b>Subir datos privados.</b> En un repositorio público todo se ve: nada de contraseñas, teléfonos ni archivos internos.</li>
<li><b>Pedir todo de una.</b> Un sitio entero en un solo pedido sale genérico. Mejor una página modelo y después el resto.</li>
<li><b>Olvidarte de revisar.</b> Leé cada página antes de subirla: la IA puede inventar un dato o un link.</li>
</ul>
""",
"prompt": "Armame un sitio simple para publicar gratis en GitHub Pages con una lista de [TEMA]. Cada página tiene: el problema, un prompt para copiar y un video de YouTube incrustado. Explicame paso a paso cómo subirlo sin saber programar.",
"faq": [
("¿De verdad es gratis?", "Sí: GitHub Pages no cobra por publicar un sitio desde un repositorio público. Si querés un dominio propio (.com), eso sí se paga aparte."),
("¿Necesito saber HTML?", "No. Claude escribe los archivos; vos los subís y le pedís cambios en castellano."),
],
},
{
"slug": "armar-videos-de-noche-con-ia",
"num": 22,
"titulo": "Cómo hacer que la IA arme tus videos de noche (y vos solo revisás a la mañana)",
"corto": "Videos armados de noche",
"desc": "La noche del 28 al 29 de noviembre Claude armó 3 videos y los dejó programados en YouTube y TikTok mientras yo dormía. Cómo funciona la cadena y el prompt para empezar la tuya.",
"video": "tUpzMsa51Lw",
"fecha": "2026-11-29",
"cuerpo": """
<p>La noche del 28 al 29 de noviembre, mientras yo dormía, Claude armó tres videos y los dejó programados en YouTube y TikTok: uno a las 00:30, otro a las 02:30 y otro a las 04:30. Cada uno salió con su página en este sitio. A la mañana, yo reviso.</p>

<h2>Cómo es la cadena</h2>
<ol>
<li><b>Radar (03:47).</b> Una tarea programada revisa los videos de los creadores que sigo y anota los que hicieron más de 3 veces su promedio, con el gancho, la estructura y por qué pegaron. Al final deja un bloque "Para producir hoy" con la mejor idea.</li>
<li><b>Guion.</b> A la noche, otra tarea agarra esa idea y escribe un guion de 5 frases (unos 24 segundos), con qué se ve en cada una.</li>
<li><b>Voz y escenas.</b> Genera la voz, arma las escenas y transcribe el audio para revisar que se entienda cada palabra. Si una frase no se entiende, la vuelve a grabar.</li>
<li><b>Programar.</b> Lo deja programado (nunca lo publica en el momento), con la etiqueta de contenido hecho con IA, y le suma su página a este sitio.</li>
<li><b>Revisión.</b> A la mañana miro lo que quedó. Si algo no me gusta, lo cambio antes de que salga.</li>
</ol>

{prompt}

<h2>Cómo empezar sin armar todo de una</h2>
<p>No hace falta la cadena completa. Empezá solo con el guion: una tarea programada que todas las noches lea tu lista de ideas y te deje un guion listo. Cuando ese paso te sirva, sumás el siguiente.</p>

<h2>Errores comunes</h2>
<ul>
<li><b>Dejar que invente datos.</b> Pedile que use solo lo que vos le diste. Un número inventado en un video se queda ahí.</li>
<li><b>Publicar sin revisar.</b> Programalo para más tarde y miralo antes. Programado no es publicado: lo podés cambiar.</li>
<li><b>Copiar videos ajenos.</b> El radar sirve para ver qué formato funciona, no para copiar personajes, nombres ni textos.</li>
</ul>
""",
"prompt": "Todas las noches a las [HORA], leé mi lista de ideas, elegí la mejor y escribime un guion de 25 segundos en 5 frases, con qué se ve en cada una, un título y 5 hashtags. Usá solo datos que yo te haya dado.",
"faq": [
("¿Necesito programar?", "No para empezar. Una tarea programada con ese prompt ya te deja el guion todas las noches. Grabar y editar lo podés seguir haciendo vos."),
("¿Lo publica solo?", "No: lo deja programado para más tarde. Así tengo tiempo de revisarlo a la mañana y cambiarlo si hace falta."),
],
},
{
"slug": "revisar-contrato-con-ia",
"num": 23,
"titulo": "Cómo revisar un contrato con IA antes de firmarlo (sin reemplazar al abogado)",
"corto": "Revisar un contrato",
"desc": "Pasale el contrato a la IA y que te marque las cláusulas para preguntar antes de firmar, con la página de cada una y en palabras simples. Después, que te arme las preguntas para tu abogado.",
"video": "HOD2k2OEowU",
"fecha": "2026-11-29",
"cuerpo": """
<p>Te pasan un contrato de doce páginas para firmar mañana y no sos abogado. Leerlo entero con lupa no te da el tiempo, y firmarlo sin leer es peor. La IA no te va a decir si firmar o no, pero sí te puede marcar qué cláusulas conviene preguntar, para que llegues a la consulta sabiendo qué mirar.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Una lista de las cláusulas para preguntar, con la página de cada una.</li>
<li>Qué dice cada una en palabras simples.</li>
<li>Las preguntas para llevarle a tu abogado (o a quien firma por la empresa), de la más importante a la menos.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Fijate primero si podés subir ese contrato a una herramienta de IA: si es de tu empresa, preguntá qué permite. Si tiene datos personales, tapalos.</li>
<li>Subí el PDF a Claude con el prompt de abajo.</li>
<li>Abrí el contrato en cada página que te marca y leé esa cláusula vos: la IA te señala dónde mirar, no reemplaza leerla.</li>
<li>Pedile las preguntas para el abogado (el segundo pedido, más abajo) y llevalas a la consulta.</li>
</ol>

{prompt}

<h2>Qué suele marcar</h2>
<ul>
<li><b>Renovación automática:</b> el contrato se renueva solo si no avisás.</li>
<li><b>Plazo de aviso:</b> cuántos días antes tenés que avisar para cortarlo.</li>
<li><b>Aumentos:</b> si el precio puede subir y con qué tope.</li>
<li><b>Multas:</b> cuánto pagás si cortás antes.</li>
<li><b>Jurisdicción:</b> dónde se resolvería un conflicto.</li>
</ul>

<h2>Segundo pedido: las preguntas para tu abogado</h2>
<p>Con la lista armada, pedile: "Con estas cláusulas, armame las preguntas para llevarle a mi abogado, de la más importante a la menos. No me digas si firmo o no: eso lo decide un abogado." Así la consulta es más corta y no te olvidás de nada.</p>

<h2>Cuidado</h2>
<ul>
<li><b>No es asesoramiento legal.</b> La IA puede equivocarse o no conocer la ley de tu país. Para firmar algo importante, consultá a un abogado.</li>
<li><b>Verificá cada página.</b> Si te dice "pág. 7", abrí la página 7 y leé la cláusula entera.</li>
<li><b>Lo que no está también importa.</b> Preguntale qué cláusulas habituales en este tipo de contrato no encontró.</li>
</ul>

<p>En este video te muestro esta misma tarea: el contrato de doce páginas para firmar mañana, las cinco cláusulas que marca con su página y el truco de pedirle las preguntas para tu abogado.</p>
""",
"prompt": "Leé este contrato y marcá las cláusulas que debería preguntar antes de firmar: renovación, plazos de aviso, aumentos, multas, responsabilidades y jurisdicción. Para cada una: la página, qué dice en palabras simples y por qué conviene preguntarla. No me des consejo legal ni me digas si firmar.",
"faq": [
("¿Reemplaza a un abogado?", "No. Sirve para llegar preparado: saber qué cláusulas mirar y qué preguntar. La decisión de firmar, con un abogado."),
("¿Puedo subir un contrato de mi empresa?", "Primero fijate qué permite tu empresa con documentos confidenciales. Si tiene datos personales, tapalos antes de subirlo."),
],
},
{
"slug": "responder-licitacion-con-ia",
"num": 24,
"titulo": "Cómo armar la respuesta a una licitación con IA (sin que invente precios ni plazos)",
"corto": "Responder una licitación",
"desc": "Pasale el pliego a la IA y que te arme la lista de todo lo que piden, con la página de cada requisito y qué papel va en cada uno. Después, un borrador de cada respuesta con los precios y plazos en blanco para que los pongas vos.",
"video": "WdA4009rdX0",
"fecha": "2026-11-30",
"cuerpo": """
<p>Te llega una licitación de treinta páginas y la respuesta hay que entregarla el viernes. Lo difícil no es escribir: es no olvidarte de ningún requisito, porque una oferta con un papel de menos puede quedar afuera. La IA te sirve para ordenar el pliego y armar los borradores; los números y los compromisos los ponés vos.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>La lista de todo lo que pide el pliego, con la página de cada requisito.</li>
<li>Qué documento o papel va en cada uno, y cuáles todavía no tenés.</li>
<li>Un borrador de respuesta para cada requisito, en el orden del pliego, con los precios y plazos en blanco.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Fijate primero si podés subir ese pliego a una herramienta de IA: si es de tu empresa o de un organismo, preguntá qué permite.</li>
<li>Subí el PDF a Claude con el prompt de abajo.</li>
<li>Revisá la lista contra el pliego: abrí cada página que te marca y confirmá que el requisito dice eso.</li>
<li>Empezá ya a conseguir los papeles que te faltan (certificados, seguros, garantías): son los que más tardan.</li>
<li>Pedile los borradores (el segundo pedido, más abajo) y completá vos precios, plazos y cualquier compromiso.</li>
</ol>

{prompt}

<h2>Segundo pedido: un borrador de cada respuesta</h2>
<p>Con la lista armada, pedile: "Ahora escribime un borrador de respuesta para cada requisito, en el orden del pliego. Dejá en blanco los precios y los plazos, y marcame qué dato tengo que completar yo." Así tenés el texto ordenado y sabés exactamente qué falta.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Precios, plazos y compromisos los ponés vos.</b> Si la IA inventa un número, quedás obligado a cumplirlo.</li>
<li><b>Verificá cada página.</b> Si te dice "pág. 12", abrí la página 12 y leé el requisito entero.</li>
<li><b>Preguntale qué puede faltar.</b> Pedile que revise si hay requisitos de formato (firmas, sobres, foliado, fecha y hora de entrega) que no estén en la lista.</li>
<li><b>No es asesoramiento legal.</b> Para una licitación importante, que la revise quien firma por la empresa.</li>
</ul>

<p>En este video te muestro esta misma tarea: la licitación de treinta páginas para el viernes, los dieciocho requisitos con su página, los papeles que faltan y el truco de pedirle los borradores con los precios en blanco.</p>
""",
"prompt": "Leé este pliego de licitación y haceme la lista de todo lo que piden para presentar la oferta. Para cada requisito: la página, qué documento o papel va y si es obligatorio. Al final, marcame los que suelen tardar más en conseguirse. No inventes datos que no estén en el pliego.",
"faq": [
("¿Puede escribir la oferta entera?", "Puede armar el borrador de cada respuesta, pero los precios, los plazos y los compromisos tienen que salir de vos o de tu empresa."),
("¿Puedo subir el pliego a la IA?", "Si es un pliego público, en general sí; si tiene información confidencial de tu empresa, fijate primero qué permite."),
],
},
{
"slug": "revisar-audio-de-videos-con-ia",
"num": 25,
"titulo": "Cómo hacer que la IA revise el audio de tus videos (y corrija las frases que no se entienden)",
"corto": "Revisar el audio con IA",
"desc": "Antes de programar cada video, una IA lo transcribe y lo compara con el guion. En cuatro noches encontró siete frases que no se entendían y las cambió sola. Cómo funciona y el prompt para hacerlo con tus videos.",
"video": "MYFOpJ_e5-s",
"fecha": "2026-11-30",
"cuerpo": """
<p>Mis videos cortos se arman de noche con una voz generada con IA. El problema: a veces la voz pronuncia una palabra de una forma que no se entiende. Por eso, antes de programar cada video, otra IA lo escucha, lo pasa a texto y lo compara con el guion palabra por palabra. Entre el 26 y el 30 de noviembre, en cuatro noches, encontró siete frases que no se entendían y las cambió sola.</p>

<h2>Cómo funciona</h2>
<ol>
<li><b>Transcribir.</b> Se pasa el audio de cada frase por un programa de transcripción automática (yo uso Whisper, que es gratis y corre en la compu).</li>
<li><b>Comparar.</b> Se pone al lado lo que dice el guion y lo que se oyó. Si una palabra no coincide, esa frase no pasa.</li>
<li><b>Reescribir.</b> Se cambia la frase por otra que diga lo mismo pero se entienda mejor al escucharla, y se vuelve a grabar.</li>
<li><b>Volver a probar.</b> Recién cuando las cinco frases se entienden, el video se programa. A la mañana, yo reviso.</li>
</ol>

<h2>Casos reales de esta semana</h2>
<ul>
<li>"Los que triplicaron sus vistas" se oía "te implicaron". Ahora dice "los videos que hicieron el triple de vistas".</li>
<li>"El pedido para copiar" se oía "el periodo para copiar". Ahora dice "el texto para copiar".</li>
<li>"Yo solo apruebo" se oía "apluevo". Ahora dice "Yo solo reviso y apruebo".</li>
<li>"Parte diez" se oía "Parterías". Ahora dice "Parte número diez".</li>
<li>"La IA", dicho como dos letras, no se entendía. Ahora dice "inteligencia artificial".</li>
</ul>

{prompt}

<h2>Errores comunes</h2>
<ul>
<li><b>Confiar en que "suena bien".</b> Cuando escribiste el guion, tu cabeza completa lo que falta. La transcripción no: si no se entiende, lo marca.</li>
<li><b>Cambiar el sentido.</b> Pedile que proponga otra forma de decir lo mismo, no otra idea.</li>
<li><b>Las palabras en inglés.</b> Son las que más fallan con voces generadas. Escribilas como se pronuncian en el texto para la voz, y bien escritas en los subtítulos.</li>
</ul>

<p>En este video te muestro esta misma revisión: el guion al lado de lo que se oyó, la frase que no coincidía y las correcciones que hizo sola.</p>
""",
"prompt": "Te paso el guion de mi video y la transcripción automática del audio. Marcá cada palabra que no coincide y proponeme otra forma de decir esa frase que se entienda mejor al escucharla. No cambies el sentido.",
"faq": [
("¿Necesito programar?", "No. Podés pasar el audio por cualquier transcriptor (muchos editores de video ya traen subtítulos automáticos) y pegarle a la IA el guion y la transcripción con el prompt."),
("¿Sirve si grabo con mi voz?", "Sí. También detecta palabras que dijiste rápido o tapadas por la música."),
],
},
{
"slug": "informe-mensual-desde-planillas-con-ia",
"num": 26,
"titulo": "Cómo armar el informe mensual desde 3 planillas con IA (y saber de dónde sale cada número)",
"corto": "Informe mensual desde 3 planillas",
"desc": "Pasale a la IA las planillas de ventas, gastos y horas, y que te arme un informe de una página para tu jefe con las cifras que más cambiaron contra el mes pasado. El truco: que te diga de qué planilla y qué fila sale cada número.",
"video": "AgR6DKVwy-E",
"fecha": "2026-12-01",
"cuerpo": """
<p>Fin de mes: hay que armar el informe y los números están repartidos en tres planillas distintas (ventas, gastos, horas). Lo que más tiempo lleva no es escribir: es juntar, comparar con el mes anterior y encontrar qué cambió. La IA te arma el borrador en minutos; vos revisás que cada número esté bien.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Un informe de una página, listo para mandarle a tu jefe.</li>
<li>Los totales del mes de cada planilla, juntos en un solo lugar.</li>
<li>Las cuatro cifras que más cambiaron contra el mes pasado, para explicar en la reunión.</li>
<li>Al lado de cada número, de qué planilla y de qué fila sale.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Fijate primero si podés subir esas planillas a una herramienta de IA: si tienen datos de clientes o sueldos, preguntá qué permite tu empresa (o sacá esas columnas).</li>
<li>Asegurate de que cada planilla tenga también los datos del mes pasado, así puede comparar.</li>
<li>Subí las tres a Claude con el prompt de abajo.</li>
<li>Pedile el segundo pedido (más abajo): de dónde sale cada número.</li>
<li>Abrí las planillas y revisá al menos las cifras que más cambiaron antes de mandar el informe.</li>
</ol>

{prompt}

<h2>Segundo pedido: de dónde sale cada número</h2>
<p>Con el informe armado, pedile: "Al lado de cada número del informe poné de qué planilla y de qué fila sale. Si un número lo calculaste vos, mostrame la cuenta." Así podés revisar en un minuto cada cifra, y si tu jefe pregunta, sabés de dónde salió.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Revisá los números antes de mandarlo.</b> La IA puede sumar mal una columna o confundir un mes: por eso le pedís la fila.</li>
<li><b>Los porcentajes, contra qué.</b> Que diga siempre contra qué mes compara.</li>
<li><b>Las explicaciones las ponés vos.</b> La IA ve que las horas extra subieron; por qué subieron lo sabés vos.</li>
</ul>

<p>En este video te muestro esta misma tarea: las tres planillas, el informe de una página con las cuatro cifras que más cambiaron y el truco de pedirle de qué fila sale cada número.</p>
""",
"prompt": "Te paso tres planillas: ventas, gastos y horas, con este mes y el mes pasado. Armame un informe de una página para mi jefe con los totales del mes y las 4 cifras que más cambiaron contra el mes pasado, con el porcentaje. No inventes datos que no estén en las planillas.",
"faq": [
("¿Puedo subir planillas de mi empresa?", "Primero fijate qué permite tu empresa. Si tienen datos personales o sueldos, sacá esas columnas antes de subirlas."),
("¿Y si las planillas tienen formatos distintos?", "No importa: decile qué hay en cada una (por ejemplo, «ventas por día», «gastos por proveedor») y que te avise si algo no se puede comparar."),
],
},
{
"slug": "cronograma-desde-notas-sueltas-con-ia",
"num": 27,
"titulo": "Cómo pasar las notas sueltas de un proyecto a un cronograma con fechas usando IA",
"corto": "Cronograma desde notas sueltas",
"desc": "Pegale a la IA las notas sueltas del proyecto y que te arme un cronograma con fechas hasta la entrega: tareas en orden, quién hace cada una y qué tiene que terminar antes. El truco: que te marque lo que no tiene fecha ni responsable en vez de inventarlo.",
"video": "CFXLdaYu8dA",
"fecha": "2026-12-01",
"cuerpo": """
<p>Tu jefe te pide el cronograma del proyecto y lo único que tenés son notas sueltas: un \"llamar a Marta\" en el celular, un \"¿presupuesto?\" en un papel, lo que quedó de la última reunión. Ordenar todo eso a mano lleva una tarde. La IA te arma el borrador en minutos; vos completás lo que falta y lo revisás.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Una lista de tareas en orden, agrupadas por semana, hasta la fecha de entrega.</li>
<li>Quién hace cada tarea.</li>
<li>Qué tarea tiene que terminar antes de que empiece otra.</li>
<li>Una lista aparte con lo que tus notas no dicen (fechas o responsables que faltan), para que lo completes vos.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Juntá todas las notas en un solo texto: copiá las del celular, sacale foto a las de papel y pegá lo que tengas de mails o reuniones.</li>
<li>Escribí arriba la fecha de entrega y quiénes trabajan en el proyecto.</li>
<li>Pegáselo a Claude con el prompt de abajo.</li>
<li>Hacé el segundo pedido (más abajo): que te marque lo que falta.</li>
<li>Completá los huecos, revisá que las fechas sean posibles y recién ahí mandáselo a tu jefe.</li>
</ol>

{prompt}

<h2>Segundo pedido: que te marque lo que falta</h2>
<p>Con el cronograma armado, pedile: \"Marcame qué tareas de mis notas no tienen fecha ni responsable, y no las completes vos: preguntame. Avisame también si alguna fecha choca con otra.\" Así la IA no inventa una fecha que nadie prometió, y vos ves en un minuto qué tenés que preguntar.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Las fechas las confirmás vos.</b> La IA no sabe cuánto tarda la imprenta ni quién está de vacaciones.</li>
<li><b>Nada inventado.</b> Si una tarea aparece en el cronograma y no estaba en tus notas, preguntá de dónde salió.</li>
<li><b>Datos del proyecto.</b> Si las notas tienen datos de clientes, fijate antes qué permite tu empresa.</li>
</ul>

<p>En este video te muestro esta misma tarea: las veinte notas sueltas, el cronograma de seis semanas con quién hace cada cosa y el truco de pedirle que marque lo que falta.</p>
""",
"prompt": "Te paso todas mis notas sueltas de un proyecto. La entrega es el [FECHA] y trabajamos [NOMBRES]. Armame un cronograma por semana hasta la entrega: cada tarea con fecha de inicio y fin, quién la hace y qué tiene que estar terminado antes. Usá solo lo que está en mis notas.",
"faq": [
("¿Me sirve si las notas están desordenadas o en papel?", "Sí: sacales foto o copialas como estén. La IA las ordena; lo importante es que estén todas."),
("¿Y si no sé cuánto tarda cada tarea?", "Decíselo y pedile que te pregunte. Mejor una pregunta que una fecha inventada."),
],
},
{
"slug": "cinco-noches-quince-videos-con-ia",
"num": 28,
"titulo": "5 noches, 15 videos: lo que hizo mi IA mientras yo dormía (y cómo llevar la cuenta)",
"corto": "5 noches, 15 videos",
"desc": "Del 26 al 30 de noviembre, una tarea programada con Claude armó y programó 15 videos, 3 por noche, cada uno con su página en este sitio. Cómo es la rutina y el prompt para llevar la cuenta de la tuya.",
"video": "9fYq5JzjRtY",
"fecha": "2026-12-01",
"cuerpo": """
<p>Del 26 al 30 de noviembre, mientras yo dormía, una tarea programada con Claude armó quince videos: tres por noche, durante cinco noches. Cada uno quedó programado en YouTube y TikTok y con su página en este sitio (de la Tarea #13 a la #27). Una noche sola parece poco. Cinco noches seguidas ya son quince videos y quince páginas.</p>

<h2>Qué hace cada noche</h2>
<ol>
<li><b>Agarra una idea.</b> La mejor que encontró el radar de la madrugada, o la próxima de una lista.</li>
<li><b>Escribe el guion.</b> Cinco frases, unos 25 segundos, con un número concreto en la primera.</li>
<li><b>Pone la voz y arma el video.</b> Y lo escucha: si una palabra no se entiende, cambia la frase y vuelve a probar.</li>
<li><b>Lo programa y suma su página.</b> Nunca lo publica en el momento: lo deja programado, con la etiqueta de contenido hecho con IA.</li>
<li><b>Anota lo que hizo.</b> Fecha, título y dónde quedó. Así a la mañana reviso en un minuto, y al final de la semana sé cuántos salieron.</li>
</ol>

{prompt}

<h2>Por qué llevar la cuenta</h2>
<p>Lo que no se anota parece que no pasó. Con una planilla simple (fecha, título, ¿quedó listo?) ves si la rutina se está cumpliendo o si se cortó, y el domingo tenés el número real de la semana, sin adivinar.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Revisá antes de que salga.</b> Programado no es publicado: tenés tiempo para cambiarlo.</li>
<li><b>Solo datos tuyos.</b> Pedile que no invente números ni casos. En este video todo lo que se cuenta pasó de verdad.</li>
<li><b>Empezá chico.</b> Una idea y un guion por noche ya es una rutina. Grabar y editar lo podés seguir haciendo vos.</li>
</ul>

<p>En este video te muestro las cinco noches: qué hace la IA cada noche y la grilla con los quince videos que quedaron.</p>
""",
"prompt": "Cada noche a las [HORA], tomá la próxima idea de mi lista, escribí un guion de 25 segundos en 5 frases y anotá en esta planilla la fecha, el título y si quedó listo. El domingo, decime cuántos hiciste en la semana.",
"faq": [
("¿Necesito programar para esto?", "No. Una tarea programada con ese prompt ya te deja el guion y la planilla al día. La voz y el video los podés hacer vos."),
("¿Lo publica solo?", "No: lo deja programado para más tarde, así lo reviso a la mañana y lo cambio si hace falta."),
],
},
{
"slug": "pendientes-de-reunion-con-ia",
"num": 29,
"titulo": "Cómo sacar los pendientes de cada persona de una reunión grabada usando IA",
"corto": "Pendientes de una reunión",
"desc": "Pasale a la IA la transcripción de la reunión y que te saque los pendientes de cada persona, con su fecha. El truco: que te escriba un mensaje para cada uno, solo con lo suyo, listo para mandar.",
"video": "F8gdCl5SSXg",
"fecha": "2026-12-02",
"cuerpo": """
<p>Reunión de cuarenta y cinco minutos, todos hablaron, se acordaron cosas, y al final nadie anotó quién tenía que hacer qué. Dos días después, cada uno se acuerda de otra cosa. Si la reunión quedó grabada (Zoom, Meet y Teams pueden sacar la transcripción), la IA te arma la lista de pendientes en un minuto.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Los pendientes agrupados por persona.</li>
<li>La fecha que se dijo para cada uno (o \"sin fecha\" si nadie la dijo).</li>
<li>Una lista aparte con lo que quedó sin dueño.</li>
<li>Un mensaje corto para cada persona, solo con lo suyo, listo para mandar.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Bajá la transcripción de la reunión (en Zoom, Meet o Teams, si la grabación la tiene activada) o pasá el audio a texto.</li>
<li>Escribí arriba quiénes estuvieron y la fecha de hoy, para que las fechas como \"el jueves\" queden bien.</li>
<li>Pegásela a Claude con el prompt de abajo.</li>
<li>Hacé el segundo pedido (más abajo): un mensaje para cada persona.</li>
<li>Revisá la lista contra lo que vos recordás y recién ahí mandala.</li>
</ol>

{prompt}

<h2>Segundo pedido: un mensaje para cada persona</h2>
<p>Con la lista armada, pedile: \"Ahora escribí un mensaje corto para cada persona, solo con sus pendientes y sus fechas, listo para mandar por WhatsApp. Si un pendiente no tiene dueño, no lo asignes: preguntame.\" Cada uno recibe solo lo suyo, y nadie tiene que leer el acta entera para saber qué le toca.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Avisá que grabás.</b> Antes de grabar una reunión, todos tienen que saberlo.</li>
<li><b>Revisá los nombres.</b> La transcripción a veces confunde quién habló; si un pendiente quedó a nombre de otro, corregilo.</li>
<li><b>Datos de la empresa.</b> Si la reunión tiene datos de clientes o internos, fijate antes qué permite tu empresa.</li>
</ul>

<p>En este video te muestro esta misma tarea: la reunión de cuarenta y cinco minutos, los nueve pendientes con su responsable y su fecha, y el truco del mensaje para cada persona.</p>
""",
"prompt": "Te paso la transcripción de una reunión de hoy, [FECHA]. Estuvimos [NOMBRES]. Sacame todos los pendientes agrupados por persona: qué tiene que hacer y para cuándo, con la fecha que se dijo. Si un pendiente no tiene responsable o fecha, ponelo aparte. Usá solo lo que se dijo en la reunión.",
"faq": [
("¿Y si la reunión no estaba grabada?", "Pegale tus notas o lo que te acuerdes: sale igual, pero revisá más con los demás."),
("¿Sirve para reuniones largas?", "Sí. Si la transcripción es muy larga, pasásela en partes y pedile la lista al final."),
],
},
{
"slug": "limpiar-lista-de-contactos-con-ia",
"num": 30,
"titulo": "Cómo limpiar un Excel de contactos y sacar los repetidos usando IA",
"corto": "Contactos sin repetidos",
"desc": "Pasale a la IA tu planilla de contactos desordenada y que junte los repetidos y deje todos los teléfonos en el mismo formato. El truco: que no borre nada y te marque los dudosos para que decidas vos.",
"video": "der1L5MHe08",
"fecha": "2026-12-02",
"cuerpo": """
<p>Ochocientos contactos juntados de varias planillas, de formularios y de lo que alguien copió a mano: el mismo cliente aparece tres veces (\"juan perez\", \"PEREZ, Juan\", \"Juan Pérez\") y cada teléfono está escrito distinto. Limpiar eso a mano lleva una tarde. Con la IA, unos minutos más el rato de revisar.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Una lista con una fila por persona, sin repetidos.</li>
<li>Los nombres escritos igual (Nombre Apellido, con mayúsculas y tildes).</li>
<li>Todos los teléfonos en el mismo formato.</li>
<li>Una columna \"Revisar\" con los casos dudosos (por ejemplo, mismo teléfono y otro nombre), para que decidas vos.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Guardá una copia del archivo original antes de empezar.</li>
<li>Subile la planilla a Claude (Excel o CSV) con el prompt de abajo, y decile qué formato de teléfono usás.</li>
<li>Pedile la lista limpia como archivo para descargar, y un resumen: cuántos había, cuántos quedaron y cuántos juntó.</li>
<li>Mirá solo las filas marcadas \"Revisar\" y decidí cada una.</li>
<li>Recién ahí reemplazá tu lista vieja.</li>
</ol>

{prompt}

<h2>Por qué pedirle que no borre nada</h2>
<p>Dos personas distintas pueden compartir un teléfono (una oficina, una familia) y dos filas con el mismo nombre pueden ser dos personas. Si la IA decide sola, podés perder un contacto real. Por eso el pedido es juntar solo lo que es seguro y marcar el resto: vos revisás siete filas en vez de ochocientas.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Datos personales.</b> Una lista de contactos tiene datos de otras personas: fijate antes qué permite tu empresa subir a una herramienta de IA.</li>
<li><b>Guardá el original.</b> Siempre trabajá sobre una copia.</li>
<li><b>Controlá los números.</b> Compará el total de antes y de después con el resumen que te da.</li>
</ul>

<p>En este video te muestro esta misma tarea: el Excel de ochocientos contactos, la lista limpia que queda y el truco de los dudosos.</p>
""",
"prompt": "Te paso mi planilla de contactos. Juntá los contactos repetidos y poné todos los teléfonos en el mismo formato: [FORMATO, por ejemplo +54 9 11 1234-5678]. Escribí los nombres como Nombre Apellido. No borres nada: si no estás seguro de que dos filas sean la misma persona, marcalas en una columna 'Revisar' y decido yo. Al final, decime cuántos contactos había, cuántos quedaron y cuántos juntaste.",
"faq": [
("¿Y si la planilla es muy grande?", "Pasásela en partes, o pedile que te arme una fórmula o un paso a paso para hacerlo en Excel con la lista completa."),
("¿Sirve para mails y direcciones?", "Sí: pedile lo mismo con la columna de mail (en minúsculas y sin espacios) o la de dirección."),
],
},
{
"slug": "transcribir-videos-gratis-con-ia",
"num": 31,
"titulo": "Cómo transcribir videos gratis en tu computadora con IA (Whisper)",
"corto": "Videos a texto, gratis",
"desc": "Pasá videos y audios a texto en tu propia computadora con Whisper, un programa gratis: sin pagar suscripción y sin subir el archivo a ningún servicio. Y con ese texto, que la IA te saque el gancho y la estructura.",
"video": "NIlMIB0ABSQ",
"fecha": "2026-12-02",
"cuerpo": """
<p>Cada madrugada, una tarea programada de mi IA revisa videos que funcionaron en mi nicho, los baja y los pasa a texto en mi propia computadora. Hoy fueron dos videos de 55 segundos, palabra por palabra. No pago nada por eso: usa Whisper, un programa gratis que convierte audio en texto.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Whisper instalado en tu computadora (Mac o Windows).</li>
<li>Un comando que pasa un video o un audio en español a un archivo de texto.</li>
<li>El archivo nunca sale de tu compu: no lo subís a ningún servicio.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Pedile a Claude el paso a paso con el prompt de abajo, diciéndole si usás Mac o Windows.</li>
<li>Seguí las instrucciones de instalación. La primera vez se baja el modelo (eso sí necesita internet, una sola vez).</li>
<li>Corré el comando con tu video. Yo uso el modelo \"small\": es rápido y entiende bien el español.</li>
<li>Abrí el archivo de texto y revisalo: los nombres propios y las palabras en inglés son lo que más se equivoca.</li>
<li>Pegale ese texto a Claude y pedile lo que necesites: un resumen, la primera frase, la estructura del video o por qué funcionó.</li>
</ol>

{prompt}

<h2>Para qué lo uso yo</h2>
<p>Con el texto de un video que pegó, la IA me arma tres cosas: el gancho (la primera frase, literal), la estructura paso a paso y por qué cree que funcionó. Con eso decido qué video hacer, con mis propios datos. También lo uso al revés: transcribo mis videos antes de publicarlos para ver si la voz se entiende.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Revisá el texto.</b> Whisper se equivoca con nombres, marcas y palabras raras.</li>
<li><b>Videos ajenos.</b> Transcribir un video para estudiarlo está bien; copiar el texto y publicarlo como tuyo, no.</li>
<li><b>La primera vez tarda más.</b> Tiene que bajar el modelo; después anda sin conexión.</li>
</ul>

<p>En este video te muestro cómo lo hace mi IA cada madrugada: los dos videos de hoy pasados a texto y lo que saca de ahí.</p>
""",
"prompt": "Explicame paso a paso, sin que tenga que saber programar, cómo instalar faster-whisper en mi computadora [Mac/Windows] y dame el comando para pasar un video en español a un archivo de texto.",
"faq": [
("¿Es realmente gratis?", "Sí: Whisper es de código abierto y corre en tu computadora. No hay suscripción ni pago por minuto."),
("¿Necesito una computadora potente?", "No para videos cortos: el modelo \"small\" anda bien en una notebook común. Los modelos más grandes son más precisos pero más lentos."),
],
},
{
"slug": "clasificar-consultas-de-clientes-con-ia",
"num": 32,
"titulo": "Cómo separar los mensajes de clientes por tipo y tener una respuesta modelo para cada uno, con IA",
"corto": "Consultas de clientes por tipo",
"desc": "Pasale a la IA los mensajes de clientes sin contestar: te los separa por tipo (precio, envío, horario, cambios), te dice cuántos hay de cada uno y te escribe una respuesta modelo por tipo. El truco: que aparte los que no encajan, para contestarlos vos.",
"video": "bgf1THSyGqs",
"fecha": "2026-12-03",
"cuerpo": """
<p>Treinta y ocho mensajes de clientes sin contestar, y la mitad pregunta lo mismo: cuánto sale, cuándo llega, si abren el sábado. Contestarlos de a uno lleva la mañana. Con la IA, primero los separás por tipo y después contestás cada tipo con la misma base.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Los mensajes separados por tipo de consulta (por ejemplo: precio, envío, horario y cambios).</li>
<li>Cuántos hay de cada tipo, para saber qué te preguntan más.</li>
<li>Una respuesta modelo por tipo, con [corchetes] donde van los datos de cada cliente.</li>
<li>Aparte, los mensajes que no encajan en ningún tipo: esos los contestás vos.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Copiá los mensajes sin contestar (del mail, del chat o de la planilla donde los juntás). Sacá teléfonos y datos que no hagan falta.</li>
<li>Pegáselos a Claude con el prompt de abajo.</li>
<li>Revisá los tipos que armó: si dos se parecen, pedile que los junte; si uno es muy grande, que lo divida.</li>
<li>Completá los [corchetes] de cada respuesta modelo con tus datos reales (precios, plazos, horarios).</li>
<li>Contestá cada tipo con su modelo, cambiando el nombre y lo puntual de cada cliente. Los que quedaron aparte, contestalos vos.</li>
</ol>

{prompt}

<h2>Por qué pedirle que aparte los que no encajan</h2>
<p>Si le pedís que meta todo en algún tipo, la IA va a forzar un mensaje raro dentro de \"precio\" o \"envío\" y ese cliente va a recibir una respuesta que no tiene nada que ver. Los que no encajan suelen ser los importantes: un reclamo, un pedido grande, alguien que ya escribió dos veces. Por eso van aparte y los mirás vos.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Los datos los ponés vos.</b> La IA no sabe tus precios ni tus plazos: que deje [corchetes] y no invente.</li>
<li><b>Datos personales.</b> Antes de pegar mensajes de clientes, fijate qué permite tu empresa.</li>
<li><b>Que no suene a robot.</b> Usá el modelo como base y sumale el nombre y una línea propia para cada cliente.</li>
</ul>

<p>Si después querés guardar esas respuestas como respuestas rápidas de WhatsApp, mirá también <a href="plantillas-whatsapp-con-ia.html">las 6 plantillas de WhatsApp para tu negocio</a>.</p>

<p>En este video te muestro esta misma tarea: los 38 mensajes, los cuatro tipos con su respuesta modelo y el truco de los que no encajan.</p>
""",
"prompt": "Te paso los mensajes de clientes que tengo sin contestar. Separalos por tipo de consulta, decime cuántos hay de cada tipo y escribí una respuesta modelo para cada tipo, corta y amable, con [corchetes] donde van los datos (precio, plazo, horario). No inventes datos. Los mensajes que no encajan en ningún tipo, ponelos aparte: esos los contesto yo.",
"faq": [
("¿Cuántos mensajes le puedo pasar?", "Decenas sin problema. Si son cientos, pasáselos en partes y pedile que use los mismos tipos en todas."),
("¿Y si ya tengo plantillas?", "Pasáselas también y pedile que use tus plantillas para cada tipo, en vez de escribir nuevas."),
],
},
{
"slug": "conectores-de-ia-cada-madrugada",
"num": 33,
"titulo": "Los 3 conectores que usa mi IA cada madrugada (y cómo elegir los tuyos)",
"corto": "3 conectores de madrugada",
"desc": "Un conector le da a la IA acceso a una herramienta: tu computadora, el navegador o una carpeta de documentos. Así uso tres en una tarea programada que corre a las 3:47, y un prompt para que la IA te diga qué podés hacer con los conectores que ya tenés.",
"video": "tGtxifwhS18",
"fecha": "2026-12-03",
"cuerpo": """
<p>Cada madrugada, a las 3:47, corre una tarea programada de mi IA mientras duermo. Para hacer su trabajo usa tres conectores: mi Mac, Chrome y mi proyecto. Un conector es eso: una puerta que le das a la IA hacia una herramienta concreta, con permisos que elegís vos.</p>

<h2>Los tres que uso de verdad</h2>
<ul>
<li><b>Mi Mac.</b> Corre comandos en mi computadora: el script que revisa los videos nuevos de mi nicho, los baja y los pasa a texto con Whisper (gratis, en la propia compu).</li>
<li><b>Chrome.</b> Lee los reels que más se comparten en mi nicho, solo para leer: no da like, no comenta, no publica nada.</li>
<li><b>Mi proyecto.</b> Es la carpeta de documentos que comparto con la IA. Ahí me deja el análisis de lo que funcionó y la idea del video de la noche.</li>
</ul>

<h2>Cómo elegir los tuyos</h2>
<ol>
<li>Preguntale a tu IA qué conectores tenés disponibles, con el prompt de abajo.</li>
<li>Elegí uno solo para empezar: el que toque una tarea que hacés todos los días.</li>
<li>Dale el permiso mínimo: si solo tiene que leer, que solo lea.</li>
<li>Probá la tarea una vez con vos mirando. Recién cuando sale bien, dejala programada.</li>
<li>Pedile que deje el resultado siempre en el mismo lugar (un documento, una planilla) para revisarlo a la mañana.</li>
</ol>

{prompt}

<h2>Cuidado</h2>
<ul>
<li><b>Permisos.</b> Cada conector le abre una puerta a la IA. No conectes lo que no vas a usar.</li>
<li><b>Nada de contraseñas.</b> Si una cuenta pide volver a entrar, que la tarea avise y pare: el login lo hacés vos.</li>
<li><b>Revisá a la mañana.</b> La IA trabaja de noche, pero las decisiones las tomás vos.</li>
</ul>

<p>En este video te muestro los tres conectores de esta madrugada: la Mac pasando videos a texto, Chrome leyendo los reels más compartidos y el documento con la idea del día.</p>
""",
"prompt": "¿Qué conectores tenés disponibles ahora? Para cada uno, decime en una línea qué podés hacer con él y proponeme una tarea diaria que lo use y que yo pueda dejar programada.",
"faq": [
("¿Qué es un conector?", "Una conexión que le das a la IA con una herramienta concreta (tu computadora, el navegador, tu mail, una carpeta) para que pueda leer o hacer cosas ahí, con los permisos que vos elijas."),
("¿Tengo que saber programar?", "No. Los conectores se activan desde la configuración de la app; lo que sí conviene es empezar con uno y probarlo con vos mirando."),
],
},
{
"slug": "comparar-presupuestos-con-ia",
"num": 34,
"titulo": "Cómo comparar 3 presupuestos de proveedores en una sola tabla, con IA",
"corto": "Comparar 3 presupuestos",
"desc": "Pasale a la IA los presupuestos de tus proveedores, aunque cada uno venga en otro formato: te los pone en una tabla con precio total, plazo de entrega, garantía y forma de pago. El truco: que marque lo que cada uno no dice, para preguntarlo antes de elegir.",
"video": "7fuH0zAtEM0",
"fecha": "2026-12-04",
"cuerpo": """
<p>Te llegaron tres presupuestos: uno en PDF, otro como foto de una hoja y el tercero escrito en el cuerpo de un mail. Cada uno ordena las cosas a su manera y tu jefe quiere saber hoy con cuál se va. Antes de comparar, hay que ponerlos en el mismo formato, y eso es justo lo que la IA hace rápido.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Una tabla con los tres proveedores en columnas, uno al lado del otro.</li>
<li>En las filas: precio total, plazo de entrega, garantía y forma de pago (y lo que vos sumes).</li>
<li>Marcado \"no lo dice\" en cada dato que un presupuesto no trae.</li>
<li>La lista de preguntas para mandarle a cada proveedor antes de decidir.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Juntá los tres presupuestos: el PDF, la foto (que se lea bien) y el texto del mail.</li>
<li>Pasáselos a Claude juntos, con el prompt de abajo.</li>
<li>Si hay algo que a vos te importa y no está en la tabla (por ejemplo, el costo del envío o la instalación), pedile que sume esa fila.</li>
<li>Mandale a cada proveedor sus preguntas y, cuando contesten, pedile a la IA que complete la tabla.</li>
<li>Recién ahí, elegí. Si querés, pedile que te diga qué cambia si priorizás precio o si priorizás plazo.</li>
</ol>

{prompt}

<h2>Por qué pedirle que marque lo que falta</h2>
<p>El presupuesto más barato muchas veces es el que no dice cuánto cuesta el envío o que no tiene garantía. Si la IA rellena ese hueco con lo que \"suele\" ser, la comparación queda mal y elegís por un dato que nadie te dio. Con \"no lo dice\" a la vista, sabés exactamente qué preguntar y comparás con datos reales.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Revisá los números.</b> Compará cada precio de la tabla con el presupuesto original antes de decidir.</li>
<li><b>Mismo producto.</b> Fijate que los tres coticen lo mismo (cantidades, modelo, impuestos incluidos o no).</li>
<li><b>La decisión es tuya.</b> La tabla te ordena la información; el proveedor lo elegís vos (o tu jefe).</li>
</ul>

<p>En este video te muestro esta misma tarea: los tres presupuestos en formatos distintos, la tabla con los cuatro datos y el truco de marcar lo que no dicen.</p>
""",
"prompt": "Comparame estos 3 presupuestos en una tabla: precio total, plazo de entrega, garantía y forma de pago, uno al lado del otro. Si un presupuesto no dice algo, no lo inventes: marcalo \"no lo dice\" y armame las preguntas para mandarle a cada proveedor antes de elegir.",
"faq": [
("¿Y si los presupuestos son de más de 3 proveedores?", "Funciona igual con 4 o 5. Si son muchos, pedile primero que descarte los que no cumplen lo mínimo (por ejemplo, el plazo) y compará el resto."),
("¿Puede leer una foto de un presupuesto en papel?", "Sí, si la foto se lee bien. Igual revisá los números de esa columna con el papel, porque una cifra borrosa se puede leer mal."),
],
},
{
"slug": "orden-del-dia-desde-mails-con-ia",
"num": 35,
"titulo": "Cómo armar el orden del día de una reunión desde el hilo de mails, con IA",
"corto": "Orden del día desde los mails",
"desc": "Pasale a la IA el hilo de mails de la reunión: te arma el orden del día con cada tema, quién lo trajo y cuántos minutos le toca. El truco: que aparte las preguntas que se pueden contestar por mail, sin reunión.",
"video": "GU0iaeCIclk",
"fecha": "2026-12-04",
"cuerpo": """
<p>La reunión es el martes y el hilo ya tiene 27 mails: uno quiere hablar de la fecha de entrega, otro suma el presupuesto, alguien pregunta por las vacaciones en el mail número 19 y nadie sabe qué se va a tratar. Ordenar eso a mano lleva un buen rato. La IA lo lee entero y te devuelve el orden del día en segundos.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>El orden del día: cada tema en una línea, en el orden en que conviene tratarlos.</li>
<li>Al lado de cada tema, quién lo propuso en el hilo.</li>
<li>Los minutos para cada tema, sin pasarte del tiempo de la reunión.</li>
<li>Aparte, las preguntas que se pueden contestar por mail y no necesitan reunión.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Abrí el hilo y copiá todos los mails (o reenviátelo y pegá el texto completo). Si tu programa de correo permite exportarlo, mejor.</li>
<li>Pegáselo a Claude con el prompt de abajo. Cambiá los 45 minutos por lo que dure tu reunión.</li>
<li>Revisá que no falte ningún tema y que el orden tenga sentido (lo urgente o lo que necesita decisión, primero).</li>
<li>Contestá por mail las preguntas que quedaron aparte, antes de la reunión.</li>
<li>Mandá el orden del día a todos los del hilo, así cada uno llega sabiendo de qué se habla.</li>
</ol>

{prompt}

<h2>Por qué apartar las preguntas que se contestan por mail</h2>
<p>En un hilo largo hay muchas cosas que no son temas de reunión: \"¿a qué hora es?\", \"¿me pasás el archivo?\", \"¿lo de las vacaciones ya está?\". Si entran al orden del día, se comen los minutos de lo importante. Con esas preguntas en una lista aparte, las resolvés antes con una respuesta corta y la reunión queda para lo que de verdad hay que decidir juntos.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Que no invente temas.</b> Por eso el prompt dice \"no inventes temas que no estén en el hilo\". Si ves uno que nadie pidió, borralo.</li>
<li><b>Revisá los nombres.</b> Fijate que cada tema esté asignado a la persona que de verdad lo propuso.</li>
<li><b>Datos privados.</b> Si el hilo tiene información confidencial, usá la IA que tu empresa permite.</li>
</ul>

<p>En este video te muestro esta misma tarea: el hilo de 27 mails, el orden del día con 5 temas y sus minutos, y el truco de apartar lo que se contesta por mail.</p>
""",
"prompt": "Con este hilo de mails armame el orden del día de la reunión: cada tema con quién lo propuso y cuántos minutos le damos, sin pasarnos de 45. Aparte, listame las preguntas que se pueden contestar por mail, sin reunión. No inventes temas que no estén en el hilo.",
"faq": [
("¿Y si el hilo es muy largo?", "Pegalo entero igual: Claude lee hilos largos sin problema. Si son varios hilos, pegalos juntos y decile que son de la misma reunión."),
("¿Sirve para una reunión que ya tiene orden del día?", "Sí: pasale el orden del día y el hilo, y pedile que te diga qué temas del hilo faltan y cuáles se pueden sacar."),
],
},
{
"slug": "ia-que-trabaja-cuatro-turnos",
"num": 36,
"titulo": "Pago 200 dólares de IA por mes y trabaja 4 turnos: mis tareas programadas",
"corto": "La IA en 4 turnos",
"desc": "Una tarea programada es un pedido que la IA hace sola, todos los días a la misma hora. Estos son los 4 turnos que tengo andando (3:47, 7:41, 21:43 y 23:13), qué deja listo cada uno y un prompt para armar los tuyos.",
"video": "6kTqCDEoh6E",
"fecha": "2026-12-04",
"cuerpo": """
<p>Pago 200 dólares por mes de IA. Lo que más me rinde no es el chat: son las <b>tareas programadas</b>, pedidos que la IA hace sola, todos los días a la misma hora, mientras yo hago otra cosa. Hoy tengo cuatro turnos andando.</p>

<h2>Mis 4 turnos</h2>
<ol>
<li><b>03:47 · Radar de virales.</b> Revisa los videos que están explotando en mi nicho, los pasa a texto y me deja en un documento qué funcionó y la idea del día.</li>
<li><b>07:41 · Novedad del día.</b> Busca la noticia de tecnología del día, escribe el guion y deja el video programado para las 18:00.</li>
<li><b>21:43 · El video de la noche.</b> Toma la idea del radar, arma el video (como este), lo revisa escuchándolo y lo deja programado.</li>
<li><b>23:13 · Comentarios.</b> Contesta los comentarios del canal y fija el comentario con la guía gratis.</li>
</ol>

<h2>Cómo armar los tuyos</h2>
<ol>
<li>Anotá qué hacés todos los días a la misma hora: revisar algo, juntar datos, contestar mensajes.</li>
<li>Elegí una sola tarea para empezar, la más repetitiva.</li>
<li>Escribí el pedido completo: qué mira, qué hace y dónde deja el resultado.</li>
<li>Probala una vez con vos mirando. Cuando sale bien, programala a una hora fija.</li>
<li>Pedile que deje todo en el mismo lugar para revisarlo en dos minutos.</li>
</ol>

{prompt}

<h2>Cuidado</h2>
<ul>
<li><b>Revisá lo que deja.</b> La IA trabaja sola, pero lo que sale con tu nombre lo aprobás vos.</li>
<li><b>Permisos mínimos.</b> Si una tarea solo tiene que leer, que solo lea.</li>
<li><b>Nada de contraseñas.</b> Si algo pide volver a entrar, que avise y pare.</li>
</ul>

<p>En este video te muestro los cuatro turnos en un reloj de 24 horas: 3:47, 7:41, 21:43 y 23:13.</p>
""",
"prompt": "Mirá lo que hago todos los días en mi trabajo y proponeme 4 tareas que una IA pueda hacer sola en horarios fijos. Para cada una: a qué hora, qué hace y qué me deja listo para revisar.",
"faq": [
("¿Qué es una tarea programada?", "Un pedido que dejás escrito una vez y que la IA hace sola todos los días (o cada semana) a la hora que elegís."),
("¿Necesito pagar 200 dólares?", "No. Ese es mi plan; para empezar con una o dos tareas alcanza con un plan más chico. Fijate qué incluye el tuyo."),
],
},
{
"slug": "nota-de-traspaso-antes-de-vacaciones-con-ia",
"num": 37,
"titulo": "Cómo dejar la nota de traspaso antes de irte de vacaciones, con IA",
"corto": "Nota de traspaso para las vacaciones",
"desc": "Te vas dos semanas y tenés 14 temas abiertos: pasale tus notas a la IA y te arma la nota de traspaso, con cómo está cada tema, qué sigue y a quién llamar. El truco: que marque arriba lo que vence mientras no estás.",
"video": "13RjT17sSQQ",
"fecha": "2026-12-05",
"cuerpo": """
<p>Te vas dos semanas de vacaciones y tenés 14 temas abiertos: un pedido que falta enviar, un seguro que hay que renovar, un proveedor al que le faltan papeles. Quien te cubre no sabe nada de eso, y si no se lo dejás claro, te van a llamar a la playa. Escribir la nota de traspaso a mano lleva una tarde. Con la IA, la tenés en minutos a partir de las notas que ya tenés.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Una nota con cada tema abierto, uno por renglón.</li>
<li>Para cada tema: cómo está hoy, qué es lo próximo que hay que hacer y a quién llamar.</li>
<li>Arriba de todo, los temas que vencen mientras no estás, con su fecha.</li>
<li>Marcado con \"preguntar\" lo que no está claro en tus notas, para que lo completes vos.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Juntá lo que tengas: tus notas, la lista de pendientes, los mails importantes de la última semana. No hace falta ordenarlo.</li>
<li>Pegáselo a Claude con el prompt de abajo.</li>
<li>Revisá la lista de lo que vence: que estén todas las fechas y que sean las correctas.</li>
<li>Completá a mano lo que quedó como \"preguntar\" y sumá los teléfonos o mails de cada contacto.</li>
<li>Mandásela a quien te cubre un par de días antes de irte, así te pregunta lo que no entienda mientras todavía estás.</li>
</ol>

{prompt}

<h2>Por qué marcar arriba lo que vence</h2>
<p>En una nota de 14 temas, lo que más importa son los dos o tres que no pueden esperar a que vuelvas: una póliza que vence, una entrega comprometida. Si quedan en el medio de la lista, se pierden. Arriba y con la fecha, quien te cubre sabe por dónde empezar el primer día.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Que no invente.</b> Por eso el prompt pide \"preguntar\" cuando falta un dato. Si ves un estado o una fecha que no está en tus notas, corregila.</li>
<li><b>Revisá los contactos.</b> Fijate que cada tema tenga a la persona correcta para llamar.</li>
<li><b>Datos privados.</b> Si tus notas tienen información confidencial, usá la IA que tu empresa permite.</li>
</ul>

<p>En este video te muestro esta misma tarea: los 14 temas abiertos, la nota de traspaso con cómo está cada uno, qué sigue y a quién llamar, y el truco de marcar lo que vence.</p>
""",
"prompt": "Con estas notas armame la nota de traspaso para quien me cubre en las vacaciones: cada tema con cómo está, qué sigue y a quién llamar. Marcame arriba los que vencen mientras no estoy, con su fecha. Si de un tema no sé algo, poné \"preguntar\", no lo inventes.",
"faq": [
("¿Sirve si me voy solo unos días?", "Sí: pedile solo los temas que se mueven esos días y que deje afuera el resto."),
("¿Y si me cubren dos personas?", "Decíselo en el prompt y pedile que separe la nota en dos, una para cada persona, con sus temas."),
],
},
{
"slug": "resumir-encuesta-con-ia",
"num": 38,
"titulo": "Cómo resumir las respuestas abiertas de una encuesta con IA",
"corto": "Encuesta → 5 temas",
"desc": "Tenés 60 respuestas abiertas y te piden el resumen hoy: pasáselas a la IA y te las agrupa en 5 temas, con cuántas personas dijeron cada cosa y una frase de ejemplo. El truco: que copie las frases tal cual, sin inventar.",
"video": "1ssMAbHfF9g",
"fecha": "2026-12-06",
"cuerpo": """
<p>Hiciste una encuesta con una pregunta abierta y volvieron 60 respuestas, cada una escrita a su manera. Tu jefe quiere saber hoy qué dijo la gente. Leerlas todas, anotar lo que se repite y contar a mano lleva horas. Con la IA tenés un primer resumen en minutos, y tu trabajo pasa a ser revisarlo.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Las respuestas agrupadas en 5 temas como máximo.</li>
<li>Para cada tema, cuántas personas lo mencionaron.</li>
<li>Una frase de ejemplo de cada tema, copiada tal cual la escribió alguien.</li>
<li>Aparte, las respuestas que no encajan en ningún tema.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Exportá las respuestas a una planilla o copialas en un texto, una por renglón. Si podés, sacá antes los nombres y los mails.</li>
<li>Pasáselas a Claude con el prompt de abajo.</li>
<li>Mirá los números: la suma de todos los temas más las que quedaron aparte tiene que dar el total de respuestas (si una respuesta toca dos temas, pedile que te diga cuántas son).</li>
<li>Buscá dos o tres frases de ejemplo en tu planilla, para confirmar que existen y que están copiadas igual.</li>
<li>Leé las que quedaron aparte: a veces ahí está lo más interesante.</li>
</ol>

{prompt}

<h2>Por qué pedirle que copie las frases tal cual</h2>
<p>Cuando la IA resume, tiende a escribir con sus palabras. En una encuesta eso es un problema: una frase de ejemplo que nadie escribió puede terminar en la presentación de tu jefe. Si le pedís la frase copiada tal cual, la podés buscar en la planilla y comprobarla en segundos. Lo mismo con los números: pedile que cuente, no que estime.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Revisá los números.</b> Si algo no suma, pedile que te muestre qué respuestas puso en cada tema.</li>
<li><b>Los temas los podés cambiar.</b> Si dos temas son casi lo mismo, pedile que los una; si uno es muy grande, que lo separe.</li>
<li><b>Datos privados.</b> Sacá nombres y datos personales antes de pegar las respuestas, y usá la IA que tu empresa permite.</li>
</ul>

<p>En este video te muestro esta misma tarea: las 60 respuestas abiertas, los 5 temas con cuántas personas dijeron cada cosa y una frase de ejemplo, y el truco de que copie las frases tal cual.</p>
""",
"prompt": "Agrupá estas respuestas de la encuesta en 5 temas como máximo. Para cada tema: cuántas personas lo mencionan (contalas, no estimes) y una frase de ejemplo copiada tal cual, sin cambiarle nada. Las respuestas que no encajen en ningún tema, listalas aparte.",
"faq": [
("¿Sirve con encuestas de 300 o 500 respuestas?", "Sí. Si son muchas, pasáselas en un archivo (planilla o texto) en vez de pegarlas, y pedile que te diga el total que leyó para confirmar que no se salteó ninguna."),
("¿Puedo pedirle los temas que yo quiero?", "Sí: escribí en el prompt los temas que te interesan y pedile que ponga cada respuesta en uno de esos, y las demás aparte."),
],
},
{
"slug": "comparar-versiones-de-documento-con-ia",
"num": 39,
"titulo": "Cómo encontrar qué cambió entre dos versiones de un documento con IA",
"corto": "2 versiones → 7 cambios",
"desc": "Te mandaron la versión nueva de un documento de 20 páginas y no dice qué cambió: pasale las dos a la IA y te lista cada cambio con su página, lo que decía antes y lo que dice ahora. El truco: que ponga arriba los que cambian plata o fechas.",
"video": "yT58IdotUjA",
"fecha": "2026-12-06",
"cuerpo": """
<p>Te llega la versión nueva de un acuerdo, una política o un procedimiento: 20 páginas, y nadie te dice qué cambió. Si no tiene control de cambios, la única forma es leer las dos versiones lado a lado, renglón por renglón. Con la IA tenés la lista de cambios en minutos, y tu trabajo pasa a ser revisar los que importan.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>La lista de todos los cambios entre las dos versiones.</li>
<li>Para cada cambio, la página donde está.</li>
<li>Lo que decía antes y lo que dice ahora, uno al lado del otro.</li>
<li>Arriba de todo, los cambios que tocan plata o fechas.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Juntá las dos versiones en PDF o Word y llamalas de forma que se note cuál es cuál (por ejemplo, <i>v1</i> y <i>v2</i>).</li>
<li>Pasáselas a Claude con el prompt de abajo, aclarando cuál es la vieja y cuál la nueva.</li>
<li>Empezá por los de arriba: los que cambian plata o fechas. Abrí la página que te dice y confirmá el cambio en el documento.</li>
<li>Mirá los que marcó "revisar": ahí la IA no estaba segura.</li>
<li>Si querés un resumen para mandar, pedile que lo arme en 3 renglones con los cambios importantes.</li>
</ol>

{prompt}

<h2>Por qué pedirle que ponga arriba plata y fechas</h2>
<p>En una lista de 7 cambios, no todos pesan igual: que cambie la persona de contacto no es lo mismo que pasar de pagar a 30 días a pagar a 60. Si le pedís que ordene por lo que te afecta, lo importante no queda escondido en el medio de la lista y sabés qué revisar primero.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Revisá cada cambio importante en el documento.</b> Con la página es rápido, y es la forma de estar seguro.</li>
<li><b>Los cambios de formato pueden confundir.</b> Si un párrafo se movió de lugar, puede aparecer como borrado y agregado. Pedile que te diga si es un cambio de texto o solo de lugar.</li>
<li><b>No reemplaza una revisión legal.</b> Si es un contrato, usá la lista para saber qué preguntar, no para decidir solo.</li>
<li><b>Datos privados.</b> Usá la IA que tu empresa permite para documentos internos.</li>
</ul>

<p>En este video te muestro esta misma tarea: las dos versiones de 20 páginas, los 7 cambios con su página y lo que decía antes y ahora, y el truco de poner arriba los que cambian plata o fechas.</p>
""",
"prompt": "Compará estas dos versiones del documento y listame todos los cambios: para cada uno, la página, lo que decía antes y lo que dice ahora. Poné arriba los que cambian plata o fechas. Si no estás seguro de un cambio, marcalo \"revisar\", no lo inventes.",
"faq": [
("¿Y si el documento tiene 100 páginas?", "Sirve igual. Pasale los dos archivos y pedile al final que te diga cuántas páginas leyó de cada uno, para confirmar que no se salteó nada."),
("¿Sirve con planillas?", "Sí: pasale las dos planillas y pedile los cambios por hoja, fila y columna, con el valor de antes y el de ahora."),
],
},
{
"slug": "armar-un-empleado-digital-con-ia",
"num": 40,
"titulo": "Cómo armar un empleado digital con Claude en 5 pasos (el mío trabaja a las 3:47)",
"corto": "Empleado digital en 5 pasos",
"desc": "Un empleado digital es una tarea de IA que corre sola todos los días. Así armé el mío con Claude en 5 pasos: una carpeta, una lista de contexto, permisos mínimos, una regla escrita y un ajuste a los dos días. Con el prompt para armar el tuyo.",
"video": "PIJjeGPz_ss",
"fecha": "2026-12-06",
"cuerpo": "\n<p>Le digo \"empleado digital\" a una tarea de IA que hace un trabajo sola, todos los días, a la misma hora, y me deja el resultado listo para revisar. El mío corre todas las madrugadas a las 3:47: busca los videos que más crecieron en mi tema y me deja el análisis y la idea del día. No hace falta saber programar para armar uno: son 5 pasos, los mismos que harías con una persona nueva en el trabajo.</p>\n\n<h2>Los 5 pasos</h2>\n<ol>\n<li><b>Una carpeta.</b> Su lugar de trabajo: ahí viven sus archivos y ahí deja lo que hace. El mío tiene una carpeta en mi Mac solo para él.</li>\n<li><b>Una lista de contexto.</b> Lo que tiene que saber para hacer bien la tarea. En mi caso, la lista de cuentas que tiene que mirar, separada por tema.</li>\n<li><b>Permisos mínimos.</b> Solo lo que necesita: puede usar mi Mac para correr comandos y leer Instagram en el navegador, pero solo lectura: no da like, no comenta, no publica.</li>\n<li><b>Una regla escrita.</b> Qué cuenta como \"bueno\". La mía: videos de los últimos 7 días, con al menos 3 veces las vistas normales de esa cuenta y 20.000 vistas o más.</li>\n<li><b>Un ajuste.</b> La primera semana se revisa. A los dos días de armarlo le pedí que mire solo los más virales, porque me traía demasiados.</li>\n</ol>\n\n{prompt}\n\n<h2>Por qué la regla escrita es el paso más importante</h2>\n<p>Sin regla, la IA decide sola qué es \"interesante\" y cada día te trae algo distinto. Con una regla con números (días, vistas, cuántas veces lo normal) el resultado es parejo y podés ver enseguida si se equivocó. Si algo no te sirve, cambiás la regla, no el empleado.</p>\n\n<h2>Cuidado</h2>\n<ul>\n<li><b>Empezá con permisos de solo lectura.</b> Que primero mire y te avise; recién cuando confíes, dale algo más.</li>\n<li><b>Revisá la primera semana todos los días.</b> Es cuando aparecen los ajustes.</li>\n<li><b>No automatices un proceso que no funciona.</b> Si la tarea está mal pensada, la IA la va a hacer mal más rápido.</li>\n<li><b>Datos privados.</b> Usá la IA que tu empresa permite si la tarea toca información interna.</li>\n</ul>\n\n<p>En este video te muestro los 5 pasos con mi empleado digital de verdad: la carpeta, la lista de cuentas, los permisos de solo lectura, la regla escrita y el ajuste a los dos días.</p>\n",
"prompt": "Quiero armar un empleado digital que haga [TAREA] todos los días a las [HORA]. Ayudame en 5 pasos: 1) qué carpeta y archivos necesita, 2) qué lista de contexto le doy, 3) qué permisos mínimos le doy (solo lectura donde se pueda), 4) qué regla escrita tiene que seguir, 5) cómo reviso la primera semana si lo hace bien y qué ajusto.",
"faq": [("¿Necesito saber programar?", "No. Le explicás la tarea a Claude como a una persona nueva y le pedís que la deje programada. Lo importante es que la regla esté clara."),("¿Qué tareas sirven para un empleado digital?", "Las que se repiten igual todos los días y terminan en algo para revisar: juntar novedades, ordenar mails, revisar una lista, preparar un resumen.")],
},
{
"slug": "mails-de-cobro-con-ia",
"num": 41,
"titulo": "Cómo escribir mails de cobro para facturas vencidas con IA (15 en un minuto)",
"corto": "15 facturas vencidas → 15 mails",
"desc": "Tenés 15 clientes con facturas vencidas y hay que escribirle a cada uno: pasale la planilla a la IA y te arma un mail por cliente con su número de factura, el monto y los días de atraso. El truco: que cambie el tono según cuántos días lleva vencida.",
"video": "7_M4bFUu6Dc",
"fecha": "2026-12-07",
"cuerpo": """
<p>Fin de mes, y en la planilla hay 15 facturas vencidas. Hay que escribirle a cada cliente, con su número de factura, su monto y cuántos días lleva de atraso, sin sonar igual con el que se atrasó una semana que con el que no paga hace tres meses. Hecho a mano es una tarde de copiar y pegar. Con la IA tenés los 15 borradores en un minuto, y tu trabajo pasa a ser revisarlos y mandarlos.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Un mail de cobro por cliente, listo para revisar.</li>
<li>Cada uno con su número de factura, el monto y los días de atraso.</li>
<li>El tono según el atraso: amable, firme o pidiendo una llamada.</li>
<li>Marcado con [FALTA] donde la planilla no tenía un dato.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Exportá la lista de facturas vencidas a una planilla con estas columnas: cliente, mail, número de factura, monto, fecha de vencimiento.</li>
<li>Pasásela a Claude con el prompt de abajo. Si querés, sumá cómo firmás y los datos para pagar (cuenta, link de pago).</li>
<li>Revisá primero los que marcó [FALTA]: completá el dato antes de mandar.</li>
<li>Leé los de "pedí una llamada": son los más delicados, y conviene que lleven tu nombre y tu teléfono.</li>
<li>Copiá cada mail a tu correo y mandalo vos.</li>
</ol>

{prompt}

<h2>Por qué pedirle que cambie el tono según el atraso</h2>
<p>Un cliente que se atrasó 5 días casi siempre se olvidó: un recordatorio amable alcanza y no arruina la relación. Uno que lleva 90 días necesita otra cosa: un pedido claro y una conversación. Si le das la regla con números (menos de 30, de 30 a 60, más de 60), la IA la aplica igual en los 15 mails y no tenés que decidir uno por uno.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Revisá los montos contra tu sistema.</b> La IA copia lo que dice la planilla; si la planilla está mal, el mail también.</li>
<li><b>No inventes plazos ni recargos.</b> Si tu empresa no cobra intereses por atraso, que el mail no los mencione.</li>
<li><b>Mandalos vos.</b> Revisá cada uno antes de enviarlo, sobre todo los firmes.</li>
<li><b>Datos privados.</b> Usá la IA que tu empresa permite para datos de clientes.</li>
</ul>

<p>En este video te muestro esta misma tarea: la planilla con 15 facturas vencidas, los 15 mails con factura, monto y días de atraso, y el truco de cambiar el tono según cuántos días lleva vencida.</p>
""",
"prompt": "Con esta planilla de facturas vencidas, escribí un mail de cobro por cliente con su factura, monto y días de atraso. Tono: menos de 30 días, amable; de 30 a 60, firme; más de 60, pedí una llamada. Si falta un dato, poné [FALTA], no lo inventes.",
"faq": [
("¿Sirve si tengo 100 facturas vencidas?", "Sí. Pasale la planilla entera y pedile al final que te diga cuántos mails escribió, para confirmar que no se salteó ningún cliente."),
("¿Puede mandarlos solo?", "Se puede conectar con el correo, pero para cobranzas conviene que revises y mandes vos cada mail: un monto equivocado le cae mal a cualquier cliente."),
],
},
{
"slug": "pedido-de-reposicion-de-stock-con-ia",
"num": 42,
"titulo": "Cómo saber qué reponer de tu stock con IA (200 productos → 12 para el pedido)",
"corto": "200 productos → 12 para reponer",
"desc": "Tenés 200 productos en la planilla de stock y el viernes hay que hacer el pedido: pasale la planilla a la IA y te marca los que hay que reponer, cada uno con cuántos días de stock le quedan según lo que vendés. El truco: que arme el pedido para cada proveedor.",
"video": "37Qjhv6co4w",
"fecha": "2026-12-07",
"cuerpo": """
<p>El viernes hay que hacer el pedido y la planilla de stock tiene 200 productos. Revisar uno por uno cuáles se van a terminar es una mañana entera, y siempre se escapa alguno: el que tiene bastantes unidades pero se vende muy rápido. Con la IA tenés en un minuto la lista de lo que hay que reponer, ordenada por urgencia, y tu trabajo pasa a ser revisarla y mandar el pedido.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>La lista de productos para reponer (los que tienen menos de 7 días de stock).</li>
<li>Cada uno con cuántos días le quedan, según lo que vendés por día.</li>
<li>Cuánto pedir de cada uno para cubrir 30 días.</li>
<li>Un pedido separado por proveedor, listo para mandar.</li>
<li>Marcado con [FALTA] donde la planilla no tenía un dato.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Exportá el stock a una planilla con estas columnas: producto, stock actual, proveedor.</li>
<li>Sumá lo que vendiste de cada producto en las últimas 4 semanas (otra columna u otra hoja).</li>
<li>Pasale las dos cosas a Claude con el prompt de abajo.</li>
<li>Revisá primero los que tienen 3 días o menos: esos no pueden esperar al viernes.</li>
<li>Mirá los marcados con [FALTA] y completá el dato antes de pedir.</li>
<li>Copiá cada pedido y mandalo vos a cada proveedor.</li>
</ol>

{prompt}

<h2>Por qué contar días y no unidades</h2>
<p>150 bolsas parecen muchas, pero si vendés 50 por día se terminan en 3. 2 tóners parecen pocos, pero si se usa uno por día tenés para 2. Lo que importa no es cuántas unidades hay, sino cuántos días te duran. Por eso conviene pedirle a la IA que divida el stock por lo que vendés por día: así la lista sale ordenada por lo que se termina primero, y no por lo que parece poco.</p>

<h2>Por qué pedirle el pedido por proveedor</h2>
<p>La lista de lo que falta es la mitad del trabajo; la otra mitad es separar qué le pedís a quién. Si la planilla dice el proveedor de cada producto, la IA te arma un pedido por proveedor con producto y cantidad, y no tenés que reordenar nada.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Revisá las ventas de una semana rara.</b> Si hubo una promoción o un feriado, el promedio puede engañar: decíselo a la IA para que lo tenga en cuenta.</li>
<li><b>Sumá lo que ya está pedido.</b> Si hay mercadería en camino, pasale esa lista también, para no pedir dos veces.</li>
<li><b>Mandalo vos.</b> Revisá cantidades antes de enviar cada pedido.</li>
<li><b>Datos privados.</b> Usá la IA que tu empresa permite para datos internos.</li>
</ul>

<p>En este video te muestro esta misma tarea: la planilla con 200 productos, los 12 para reponer con los días de stock que le quedan a cada uno, y el truco de armar el pedido para cada proveedor.</p>
""",
"prompt": "Con esta planilla de stock y lo que vendí las últimas 4 semanas, decime qué productos hay que reponer: los que tienen menos de 7 días de stock. Para cada uno, cuántos días le quedan y cuánto pedir para 30 días. Después armá un pedido por proveedor. Si falta un dato, poné [FALTA].",
"faq": [
("¿Y si no tengo las ventas por producto?", "Pasale dos fotos del stock con una semana de diferencia: la diferencia es lo que salió. Pedile que lo calcule y que marque los productos donde no le cierra."),
("¿Sirve para un negocio chico?", "Sí. Con 30 productos también te ahorra el repaso, y el pedido por proveedor sale igual."),
],
},
{
"slug": "un-video-para-varias-redes-con-ia",
"num": 43,
"titulo": "Un video, dos redes y una página: cómo la IA escribe un texto distinto para cada lugar",
"corto": "1 video → 2 redes + 1 página",
"desc": "Grabás o armás un video una sola vez, pero cada lugar pide otro texto: el título de YouTube, la descripción, el texto de TikTok y la página de tu sitio. Así lo hace mi IA cada noche, con el prompt para que lo hagas vos.",
"video": "YYu219SjgOk",
"fecha": "2026-12-07",
"cuerpo": """
<p>Anoche mi IA programó tres videos (a las 00:30, a las 02:30 y a las 04:30). Cada uno salió para dos redes, YouTube y TikTok, y además sumó su página a este sitio, que esa noche llegó a 42 (esta es la 43). El video se arma una sola vez; lo que cambia en cada lugar es el texto. Y ese es el trabajo que más se repite y que más rápido se puede pasar a la IA.</p>

<h2>Qué texto pide cada lugar</h2>
<ul>
<li><b>Título de YouTube:</b> corto (menos de 60 caracteres), con lo que la gente busca.</li>
<li><b>Descripción de YouTube:</b> el paso a paso, el prompt para copiar y unos pocos hashtags.</li>
<li><b>Texto de TikTok:</b> más corto y en tono de charla, con la invitación a comentar.</li>
<li><b>Página del sitio:</b> el problema, el paso a paso, el prompt y el video adentro.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Tené a mano el guion del video (o la transcripción, si lo grabaste hablando).</li>
<li>Pasáselo a Claude con el prompt de abajo.</li>
<li>Revisá que cada texto diga lo mismo que el video: ni más promesas ni datos que no están.</li>
<li>Pegá cada texto en su lugar y programá la publicación a la hora que quieras.</li>
</ol>

{prompt}

<h2>Por qué pedirle que no repita la misma frase</h2>
<p>Si los cuatro textos dicen lo mismo con las mismas palabras, el que te sigue en dos lugares siente que lee una copia. Pedirle que cada texto suene distinto (más formal en la descripción, más de charla en TikTok) hace que cada lugar tenga su propio motivo para leerlo.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Revisá antes de programar.</b> La IA puede agregar una promesa que el video no hace.</li>
<li><b>Marcá el contenido hecho con IA</b> donde la red lo pide (YouTube y TikTok tienen la opción).</li>
<li><b>Programá, no publiques a ciegas:</b> así lo revisás con calma antes de que salga.</li>
</ul>

<p>En este video te muestro cómo lo hace mi IA cada noche: un video que se abre en tres textos, programado en YouTube y en TikTok a su hora, y su página nueva en este sitio.</p>
""",
"prompt": "Te paso el guion de mi video. Escribime: 1) un título para YouTube de menos de 60 caracteres, 2) una descripción con el paso a paso y 3 hashtags, 3) un texto para TikTok más corto y en tono charla, 4) un resumen de 3 líneas para una página de mi sitio. Que cada texto suene distinto y no repitas la misma frase.",
"faq": [
("¿Sirve si grabo hablando y no tengo guion?", "Sí: pasale la transcripción del video. Si no la tenés, Whisper la saca gratis en tu computadora."),
("¿Puede programar la publicación sola?", "Se puede, pero conviene que revises cada texto antes: la IA escribe rápido, pero el que firma sos vos."),
],
},
]

ARTICULOS.append({
"slug": "horas-extra-desde-fichadas-con-ia",
"num": 44,
"titulo": "Cómo sacar las horas extra de las fichadas con IA (9 personas, un mes, sin inventar días)",
"corto": "Fichadas del mes → horas extra",
"desc": "Tenés un mes de fichadas de 9 personas y mañana hay que pasar las horas extra: pasale la planilla a la IA y te da el total de cada persona con los días exactos. El truco: que marque los días sin fichar en vez de completarlos.",
"video": "K5x78KGNNGE",
"fecha": "2026-12-07",
"cuerpo": """
<p>Fin de mes: la planilla de fichadas tiene una fila por persona y por día, con la hora de entrada y la de salida, y mañana hay que pasar las horas extra. Hacer la cuenta día por día para 9 personas es una tarde de calculadora, y es fácil equivocarse en una resta. Con la IA tenés en un minuto quién hizo horas extra, cuántas y en qué días, y tu trabajo pasa a ser revisar.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>La lista de personas que hicieron horas extra, con el total de cada una.</li>
<li>Los días exactos en que las hizo, para poder controlarlos.</li>
<li>Aparte, los días sin fichar (falta la entrada o la salida), para revisarlos con cada persona.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Exportá las fichadas del mes a una planilla con estas columnas: nombre, día, hora de entrada, hora de salida.</li>
<li>Fijate cuántas horas tiene la jornada (y si el almuerzo se descuenta): eso va en el prompt.</li>
<li>Pasale la planilla a Claude con el prompt de abajo.</li>
<li>Revisá primero la lista de días sin fichar y completala con cada persona.</li>
<li>Controlá dos o tres cuentas a mano: un día con extra y uno sin extra.</li>
<li>Recién ahí pasá los totales a sueldos.</li>
</ol>

{prompt}

<h2>Por qué pedirle que no complete nada</h2>
<p>Si un día falta la salida, la IA puede suponer un horario "normal" para que la cuenta cierre, y ese número inventado termina en un recibo de sueldo. Pidiéndole que ponga esos días aparte como "sin fichar", la cuenta queda solo con datos reales y vos sabés exactamente qué preguntar.</p>

<h2>Por qué pedirle los días y no solo el total</h2>
<p>Un total de 14 horas no se puede controlar; "6 días: 3, 4, 10, 11, 17 y 24" sí. Con los días a la vista, cualquiera puede revisar un día puntual contra la planilla, y si alguien pregunta por su cuenta, la respuesta está ahí.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Las reglas son de tu empresa.</b> Desde cuándo cuenta la hora extra, si se redondea o si el sábado vale distinto: decíselo en el prompt.</li>
<li><b>Revisá antes de pagar.</b> La IA ayuda con la cuenta, pero la responsabilidad de lo que se liquida es tuya.</li>
<li><b>Datos personales.</b> Son horarios de personas: usá la IA que tu empresa permite para datos internos.</li>
</ul>

<p>En este video te muestro esta misma tarea: un mes de fichadas de 9 personas, las 5 con horas extra con su total y sus días, y el truco de marcar los días sin fichar.</p>
""",
"prompt": "Te paso las fichadas del mes: entrada y salida de cada persona, día por día. La jornada es de [HORAS] horas. Decime quién hizo horas extra: el total de cada persona y en qué días. No completes nada: si un día falta la entrada o la salida, ponelo aparte como \"sin fichar\" para revisarlo.",
"faq": [
["¿Y si el almuerzo no se ficha?", "Decíselo en el prompt: \"descontá 1 hora de almuerzo por día\". Así la cuenta usa la misma regla que tu empresa."],
["¿Sirve si cada uno tiene otro horario?", "Sí. Agregá una columna con la jornada de cada persona y pedile que la use en vez de [HORAS]."],
],
})

ARTICULOS.append({
"slug": "preguntas-del-empleado-nuevo-con-ia",
"num": 45,
"titulo": "Cómo sacar las 10 preguntas del empleado nuevo de un manual de 40 páginas con IA (con la página de cada respuesta)",
"corto": "Manual → 10 preguntas del nuevo",
"desc": "Tenés un manual de 40 páginas y el lunes entra alguien que no lo va a leer: pasale el manual a la IA y te arma las 10 preguntas que siempre hace el nuevo, con una respuesta corta y la página donde lo dice. El truco: que aparte lo que el manual no responde.",
"video": "YZtr54vnOzE",
"fecha": "2026-12-08",
"cuerpo": """
<p>El lunes entra alguien nuevo. Hay un manual del empleado de 40 páginas que explica horarios, vacaciones, sueldo, sistemas y gastos, pero nadie lo lee entero el primer día: lo que pasa es que la persona te pregunta lo mismo diez veces en la semana. Con la IA convertís el manual en una hoja de preguntas y respuestas, cada una con la página donde está, y el nuevo encuentra solo lo que necesita.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Las 10 preguntas que más hace alguien nuevo la primera semana.</li>
<li>Una respuesta de 2 renglones para cada una, sacada del manual.</li>
<li>La página del manual donde está cada respuesta, para ir a leer el detalle.</li>
<li>Aparte, las preguntas típicas que el manual no responde, para contestarlas vos.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Conseguí el manual en PDF (o en Word) en su última versión.</li>
<li>Pasale el archivo a Claude con el prompt de abajo.</li>
<li>Revisá las respuestas contra las páginas que te marca: abrí dos o tres y fijate que diga lo mismo.</li>
<li>Contestá vos las preguntas que el manual no responde (o pedile la respuesta a quien corresponda).</li>
<li>Juntá todo en una hoja y dásela al nuevo el primer día, junto con el manual.</li>
</ol>

{prompt}

<h2>Por qué pedirle la página</h2>
<p>Una respuesta de 2 renglones sirve para el día a día, pero a veces hace falta el detalle: con la página al lado, el nuevo va directo a leer esa parte, y vos podés controlar en segundos que la IA no haya resumido mal.</p>

<h2>Por qué pedirle lo que el manual no responde</h2>
<p>Si le pedís 10 respuestas, la IA puede completar con algo que "suena lógico" aunque el manual no lo diga. Pidiéndole que use solo el manual y que ponga aparte las preguntas sin respuesta, te quedás con dos listas claras: lo que ya está escrito y lo que falta escribir. Esa segunda lista también sirve para mejorar el manual.</p>

<h2>Cuidado</h2>
<ul>
<li><b>El manual tiene que estar al día.</b> Si cambió una regla y el manual no, la respuesta va a estar vieja: revisala antes de entregarla.</li>
<li><b>Datos internos.</b> Usá la IA que tu empresa permite para documentos internos.</li>
<li><b>No reemplaza la bienvenida.</b> La hoja ayuda, pero las dudas del primer día se contestan mejor en persona.</li>
</ul>

<p>En este video te muestro esta misma tarea: un manual de 40 páginas, las 10 preguntas del nuevo con su respuesta y su página, y el truco de apartar lo que el manual no responde.</p>
""",
"prompt": "Te paso el manual del empleado. Armame las 10 preguntas que más hace alguien nuevo la primera semana, cada una con una respuesta de 2 renglones y la página donde lo dice. Usá solo lo que dice el manual. Las preguntas típicas que el manual no responde, ponelas aparte como \"el manual no lo dice\".",
"faq": [
["¿Sirve con un manual escaneado?", "Sí, si el texto se puede leer. Si la IA no encuentra la página de una respuesta, pedile que te lo diga en vez de adivinar."],
["¿Y si el manual es más largo?", "Funciona igual. Podés pedirle más preguntas o separarlas por tema (horarios, sueldo, sistemas)."],
],
})

ARTICULOS.append({
"slug": "filtrar-con-una-regla-de-numeros-con-ia",
"num": 46,
"titulo": "Cómo hacer que la IA descarte lo que no sirve con una regla con números (y no invente)",
"corto": "Regla con números → la IA descarta",
"desc": "Mi IA miró 31 reels de madrugada y los descartó a todos: no porque fueran malos, sino porque le escribí una regla con números. Así se arma un filtro que la IA aplica antes de analizar, con el prompt para copiar.",
"video": "VPFotrGBxEs",
"fecha": "2026-12-08",
"cuerpo": """
<p>Ayer a las 3:47 de la madrugada, la tarea de IA que me busca videos para analizar miró 31 reels y los descartó a todos. El mejor tenía 4.577 me gusta, y mi regla pedía 20.000 me gusta o 5.000 envíos: no llegó, así que no lo analizó. En TikTok, con otra regla (3 veces lo normal del creador y 20.000 vistas), pasaron 4, y uno lo bajó y lo pasó a texto. Esa noche no hubo nada que valiera la pena, y la IA lo dijo en una línea en vez de inventar un análisis.</p>

<h2>Por qué una regla con números</h2>
<p>Si le pedís a la IA "buscame lo mejor", siempre te va a dar algo: lo mejor de una lista mala sigue siendo malo. Con una regla con números (un mínimo de me gusta, de ventas, de días de atraso, de monto) la IA primero filtra y recién después analiza, y te dice cuántos pasaron y cuántos quedaron afuera. El "hoy no pasó ninguno" también es una respuesta útil.</p>

<h2>Paso a paso</h2>
<ol>
<li>Juntá la lista con sus números: videos con vistas, mails con fecha, productos con ventas, facturas con monto.</li>
<li>Escribí la regla con números concretos (por ejemplo: "más de 20.000 me gusta o más de 5.000 envíos").</li>
<li>Pasale la lista a Claude con el prompt de abajo.</li>
<li>Mirá el conteo: cuántos pasaron, cuántos descartó y por qué.</li>
<li>Si nunca pasa nada (o pasa todo), ajustá el número de la regla, no el pedido.</li>
</ol>

{prompt}

<h2>Qué tareas se pueden filtrar así</h2>
<ul>
<li><b>Contenido:</b> qué videos de la semana merecen que los analices.</li>
<li><b>Mails:</b> cuáles tienen más de 3 días sin respuesta y son de clientes.</li>
<li><b>Stock:</b> qué productos tienen menos de 7 días de stock.</li>
<li><b>Cobranzas:</b> qué facturas pasan de 30 días de atraso.</li>
</ul>

<h2>Cuidado</h2>
<ul>
<li><b>Los números tienen que estar en la lista.</b> Si falta un dato, pedile que lo marque como "falta" en vez de estimarlo.</li>
<li><b>Revisá el conteo de vez en cuando.</b> Abrí dos o tres descartados y fijate que la regla se haya aplicado bien.</li>
<li><b>La regla la decidís vos.</b> La IA la aplica; si el resultado no te sirve, cambiá el número.</li>
</ul>

<p>En este video te muestro lo que pasó esa madrugada: 31 reels mirados, la regla con números, el mejor que no llegó y los 4 de TikTok que sí pasaron.</p>
""",
"prompt": "Te voy a pasar una lista de [videos / mails / productos] con sus números. Antes de analizar nada, aplicá esta regla: [regla con números, por ejemplo: más de 20.000 me gusta]. Decime cuántos pasaron, cuántos descartaste y por qué, y analizá solo los que pasaron. Si no pasa ninguno, decímelo en una línea y no inventes.",
"faq": [
["¿Y si no sé qué número poner?", "Pedile primero que te muestre el promedio y el máximo de la lista. Con eso elegís un número que deje pasar solo lo que se destaca."],
["¿Puede correr sola todos los días?", "Sí, como tarea programada. Conviene que te deje el conteo por escrito, así sabés que miró aunque no haya pasado nada."],
],
})

ARTICULOS.append({
"slug": "renovar-computadoras-desde-inventario-con-ia",
"num": 47,
"titulo": "Cómo decidir qué computadoras renovar primero desde el inventario con IA (y que no adivine)",
"corto": "Inventario de PCs → cuáles renovar",
"desc": "Tenés 60 computadoras y te piden cuáles renovar primero para el presupuesto: pasale el inventario a la IA y te las ordena de la más urgente a la menos urgente, con su año, sus fallas y por qué va cada una. El truco: que no adivine y marque las que tienen datos faltantes.",
"video": "6Jy2ynXYXiA",
"fecha": "2026-12-09",
"cuerpo": """
<p>Llega el momento del presupuesto y te preguntan: "¿cuáles computadoras hay que cambiar este año?". Tenés un inventario de 60 equipos con el año de compra, la memoria, el disco y las fallas que tuvieron, pero ordenarlo a mano lleva una tarde. Con la IA lo convertís en una lista por urgencia, cada equipo con una línea que explica por qué va en ese lugar, y lo podés presentar tal cual.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Las computadoras ordenadas de la más urgente a la menos urgente para renovar.</li>
<li>Para cada una: año, memoria, disco y cuántas fallas tuvo.</li>
<li>Una línea de por qué va primero (por ejemplo: "2015, 4 GB y disco HDD, 3 fallas en el año").</li>
<li>Aparte, los equipos con datos faltantes, marcados "revisar" en vez de adivinados.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Exportá el inventario a Excel o CSV con una fila por equipo: nombre, sector, año de compra, memoria, tipo de disco y fallas del último año (si llevás tickets, contalos por equipo).</li>
<li>Pasale el archivo a Claude con el prompt de abajo.</li>
<li>Mirá los primeros de la lista: fijate que el orden tenga sentido para tu oficina (un equipo viejo en un puesto que casi no se usa puede esperar).</li>
<li>Completá los datos de los equipos marcados "revisar" y volvé a pedir el orden.</li>
<li>Pedile una tabla final con los que entran en el presupuesto de este año.</li>
</ol>

{prompt}

<h2>Por qué pedirle el "por qué" de cada una</h2>
<p>Una lista ordenada sola no convence a nadie en la reunión de presupuesto. Con una línea de motivo al lado de cada equipo, el que decide entiende por qué ese va primero, y vos podés controlar rápido que la IA haya usado los datos correctos.</p>

<h2>Por qué decirle que no adivine</h2>
<p>En casi todos los inventarios hay equipos sin año de compra o sin el dato del disco. Si no se lo aclarás, la IA puede completarlo con algo que "suena lógico" y ponerlo en un lugar equivocado. Pidiéndole que los marque "revisar" y no los ordene, te quedás con dos listas claras: lo que ya se puede decidir y lo que falta averiguar.</p>

<h2>Cuidado</h2>
<ul>
<li><b>El inventario tiene que estar al día.</b> Si un equipo ya se cambió o se le agregó memoria, corregilo antes de pedir el orden.</li>
<li><b>Datos internos.</b> Usá la IA que tu organización permite para documentos internos, y no incluyas usuarios ni contraseñas en la planilla.</li>
<li><b>La decisión es tuya.</b> La IA ordena por los datos; vos sabés qué puesto es crítico y cuál puede esperar.</li>
</ul>

<p>En este video te muestro esta misma tarea: un inventario de 60 computadoras, las 8 para cambiar ya con su año y sus fallas, y el truco de marcar las que tienen datos faltantes.</p>
""",
"prompt": "Te paso el inventario de las computadoras: año de compra, memoria, disco y fallas del último año. Ordenalas de la más urgente a la menos urgente para renovar, con una línea de por qué va cada una. No adivines: si falta el año u otro dato, marcala como \"revisar\" y no la ordenes.",
"faq": [
["¿Y si no tengo las fallas por equipo?", "Funciona igual con año, memoria y disco. Si llevás tickets de soporte, pedile primero que los cuente por equipo y después que ordene."],
["¿Sirve para impresoras o notebooks?", "Sí. Cambiá las columnas por las que importan en cada caso (por ejemplo, batería en las notebooks) y pedile el mismo orden con su motivo."],
],
})

ARTICULOS.append({
"slug": "problemas-repetidos-en-tickets-de-soporte-con-ia",
"num": 48,
"titulo": "Cómo encontrar los problemas que más se repiten en los tickets de soporte con IA (y arreglarlos de fondo)",
"corto": "Tickets de soporte → lo que más se repite",
"desc": "Tenés 120 tickets de soporte en el mes y nadie sabe qué es lo que más se repite: pasale la lista a la IA y te saca los 5 problemas que más vuelven, con cuántas veces pasó cada uno y una solución de fondo. El truco: que te muestre 3 tickets de ejemplo de cada problema para comprobar que no inventó nada.",
"video": "IBuFscIg6sE",
"fecha": "2026-12-09",
"cuerpo": """
<p>En soporte se apagan incendios todo el día: la impresora, la contraseña, el wifi, otra vez la impresora. A fin de mes hay 120 tickets cerrados y la sensación de que siempre es lo mismo, pero nadie lo contó. Con la IA convertís esa lista en los 5 problemas que más se repiten, cada uno con su cantidad y una solución de fondo, así el mes que viene hay menos tickets en vez de los mismos.</p>

<h2>Qué vas a tener al final</h2>
<ul>
<li>Los 5 problemas que más se repitieron en el mes, de mayor a menor.</li>
<li>Para cada uno: cuántos tickets tuvo (contados, no estimados).</li>
<li>Una solución de fondo para que no vuelva (por ejemplo: actualizar el driver de la impresora, avisar antes de que venza la contraseña).</li>
<li>3 números de ticket de ejemplo por problema, para que puedas comprobar que el grupo está bien armado.</li>
</ul>

<h2>Paso a paso</h2>
<ol>
<li>Exportá los tickets del mes a Excel o CSV: número, fecha, asunto y, si lo tenés, la descripción o la solución que se aplicó.</li>
<li>Sacá nombres, mails y datos personales de los usuarios: para esta tarea no hacen falta.</li>
<li>Pasale el archivo a Claude con el prompt de abajo.</li>
<li>Abrí los 3 tickets de ejemplo de cada problema: si alguno no corresponde, pedile que vuelva a agrupar.</li>
<li>Elegí una solución de fondo para el primero de la lista y medí el mes que viene si bajaron esos tickets.</li>
</ol>

{prompt}

<h2>Por qué pedirle que cuente y no que estime</h2>
<p>Si no se lo aclarás, la IA puede contestar "alrededor de 30" o "muchos". Pidiéndole que cuente, tenés un número que podés llevar a una reunión y comparar con el mes siguiente.</p>

<h2>Por qué pedirle tickets de ejemplo</h2>
<p>Agrupar es la parte donde más se puede equivocar: dos problemas parecidos pueden quedar juntos, o uno puede quedar partido en dos. Con 3 números de ticket por grupo, en un minuto revisás si el agrupamiento tiene sentido, sin tener que releer los 120.</p>

<h2>Cuidado</h2>
<ul>
<li><b>Datos de usuarios.</b> Usá la IA que tu organización permite y no subas nombres, mails ni contraseñas.</li>
<li><b>La solución de fondo es una propuesta.</b> Vos conocés tu red y tus equipos: decidí cuál conviene y cuánto cuesta.</li>
<li><b>Asuntos genéricos.</b> Si muchos tickets dicen solo "no anda", pedile que los ponga aparte en vez de adivinar el problema.</li>
</ul>

<p>En este video te muestro esta misma tarea: 120 tickets de soporte del mes, los 5 problemas que más se repiten con su cantidad y su solución de fondo, y el truco de pedir tickets de ejemplo.</p>
""",
"prompt": "Te paso los tickets de soporte del mes. Agrupalos por problema y decime los 5 que más se repiten, con cuántos tickets tiene cada uno (contalos, no estimes) y una solución de fondo para que no vuelva. De cada problema mostrame 3 números de ticket de ejemplo.",
"faq": [
["¿Y si los tickets no tienen descripción?", "Funciona con el asunto solo, pero agrupa peor. Si podés, sumá la columna con la solución que se aplicó: ayuda mucho a separar los problemas."],
["¿Puedo compararlo con el mes anterior?", "Sí. Pasale los dos meses y pedile la misma tabla con una columna por mes, así ves si la solución de fondo bajó los tickets."],
],
})
