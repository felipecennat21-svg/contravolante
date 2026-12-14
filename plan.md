# Contravolante · plan a un año (dic 2026 → dic 2027)

Documento interno. Toda ejecución (manual o programada) lo lee antes de trabajar y anota lo que hace en `registro.md`. Lo mantiene Claude; Feleps es el dueño y decide sobre dinero, cuentas y permisos.

## 1. Qué queremos ser

La referencia en español para seguir a Alonso y la F1 con datos: gráficas propias, explicaciones claras y cero errores. No competimos en exclusivas ni en velocidad de noticia: competimos en el mejor dato explicado en español, rápido.

Metas a 12 meses (se revisan cada trimestre; son ambiciosas a propósito):
- Calidad: ninguna cifra publicada sin fuente; cualquier error corregido en menos de 24 h y anotado en la web.
- Web: 24 informes de carrera de 2027 publicados como tarde el lunes siguiente; una mejora visible cada semana.
- X: de 4 seguidores (2 dic 2026) a 100 en el test de febrero, 300 tras Mónaco (junio) y 1.000 en Abu Dabi 2027.
- Medición: Vercel Web Analytics activo. Semana 1 (30 nov-6 dic): 8 visitantes, 11 páginas vistas, 5 llegan desde X (t.co). Desde el 10 dic, cada cambio de sección (#/...) envía una página vista con su ruta (/calendario, /alonso-vs...): la revisión semanal ya puede ver qué secciones se leen (la entrada directa sigue contando como "/").

## 2. Lección del 2 de diciembre (no repetir)

La web decía "21 de 22 carreras" (eran 23), "mejor resultado: 10.º en Mónaco" (fue 8.º en Sepang) y un abandono "en la vuelta 21" (fueron las vueltas 14 y 35). Causa raíz: los prompts de las tareas programadas llevaban un dato base falso ("Baréin y Arabia Saudí canceladas"; en realidad Baréin se corrió en Sepang, ronda 16) y nadie auditaba lo ya publicado cuando llegaban resultados nuevos.

Reglas que salen de ahí:
1. Calendario, resultados y clasificaciones: siempre de formula1.com (o documentos FIA), nunca de memoria ni de un prompt.
2. Cuando cambia un dato, buscar todas sus apariciones en la web (`grep`) y cambiarlas todas.
3. Auditoría completa de la web una vez por semana, no solo de lo nuevo.

Datos base verificados (formula1.com, 2 dic 2026): 2026 = 23 rondas; Arabia Saudí cancelada; Baréin corrido en Sepang el 4 oct; Abu Dabi = ronda 23 (4–6 dic). 2027 = 24 rondas y 10 Sprints (Baréin, Australia, Japón, Canadá, Mónaco, Gran Bretaña, Italia, Brasil, Catar y Abu Dabi); test 24–27 feb en Baréin.

## 3. Control de calidad (cinco pasadas, obligatorio)

1. Cifras contra una fuente fiable (la oficial o un medio solvente); no hace falta segunda fuente (decisión de Feleps, 7 dic 2026).
2. Nombres, fechas y horas. Horas siempre en hora peninsular; ojo a los cambios de hora: 28 mar 2027 (pasa a UTC+2) y 31 oct 2027 (vuelve a UTC+1, el mismo domingo del GP de México).
3. Coherencia interna: el mismo dato dicho igual en todas las secciones de la web y en X.
4. Redacción: español de España, sin relleno, lo que es opinión marcado como opinión.
5. En producción: abrir la web desplegada (o el post publicado) y comprobarlo con los ojos. Gráficas con eje desde cero, fuente en la imagen y sin solapes.

Si algo no se puede verificar, no se publica o se atribuye ("según Marca").

## 4. Competencia: en qué nos ganan y cómo les ganamos

- Medios grandes (Marca Motor, AS, Motorpasión, Motor.es, Motorsport.com, SoyMotor, DAZN): nos ganan en velocidad de noticia, acceso al paddock, vídeo y volumen. No vamos a esa guerra.
- Cuentas de datos internacionales (TracingInsights y similares): sacan telemetría y gráficas unos 30 minutos después de cada sesión, interactivas y con años de histórico. Su debilidad para nuestro público: en inglés, genéricas, sin foco en Alonso ni explicación.
- Nuestro hueco: dato verificado + explicación en español + foco Alonso/Aston Martin/Honda + diseño propio. Objetivo operativo: gráfica de Alonso publicada en menos de 45 minutos tras cada clasificación y carrera de 2027.

## 5. El bot de carrera (diseño)

Decisión de Feleps (2 dic 2026): se sigue publicando desde su Chrome con Claude in Chrome, sabiendo que las normas de X prohíben la automatización fuera de la API ("scripting the X website") y que puede acabar en suspensión. Es su cuenta y su decisión; no se vuelve a plantear salvo que X avise o cambie algo. Para reducir riesgo: ritmo humano (sin horario fijo ni separación mínima entre publicaciones y sin spam (decisión de Feleps, 7 dic 2026: se publica todo lo que valga la pena)), nada de likes ni follows automáticos, respuestas solo a quien nos escribe primero. Volumen: lo decide §16. La API oficial (unos 0,015 $ por post, etiqueta "Automated") queda como plan B si X da cualquier aviso.

Arquitectura:
- Datos: Jolpica (sucesora de Ergast, gratis) para resultados y clasificaciones; OpenF1 (histórico gratis, tiempo real de pago por uso) para posiciones, paradas, banderas y mensajes de dirección de carrera.
- Motor: GitHub Actions (gratis en repo público, trabajos de hasta 6 h) arranca el bot al empezar cada clasificación, Sprint y carrera. Detecta eventos: salida (quién lidera y qué ha hecho Alonso), cambios de posición de Alonso, coche de seguridad, bandera roja, abandonos, paradas de los que se juegan algo y resultado final.
- Redacción: plantillas propias para lo rápido; Claude redacta las piezas con contexto (salida, mitad, final) y las gráficas.
- Publicación: cola en el repo (`cola/`), una Action la publica en X por la API con las claves guardadas como secretos de GitHub (las pone Feleps, nunca Claude).
- Web: página "En directo" que lee un JSON que el bot actualiza cada 2–3 minutos.
- Seguridad: nada sin una fuente fiable (sin tope de posts por sesión, decisión de Feleps del 7 dic 2026), y un modo "sombra" (redacta pero no publica) para probarlo.

Calendario del bot: diseño y código en diciembre–enero; pruebas en sombra con datos de 2026; ensayo real en el test de Baréin (24–27 feb); en vivo desde el GP de Baréin (12–14 mar 2027). Coste estimado de X: menos de 15 $ al mes en temporada.

## 6. Hoja de ruta

Diciembre 2026: cerrar 2026 sin errores (clasificación final, informes 02 y 03, "Alonso contra todos" (hecho el 9 dic)); seguir publicando desde el Chrome de Feleps (decisión suya del 2 dic; la API de X queda como plan B si X avisa o suspende); mover los datos de la web a archivos JSON con un comprobador automático; página de correcciones; tarjeta propia por informe al compartir en X.
Enero 2027: plantilla de informe de carrera; calendario 2027 con horarios en hora peninsular en cuanto F1 los publique; panel de Alonso vivo (duelo con Stroll, puntos acumulados frente a 2026); bot en modo sombra.
Febrero: presentación del AMR27 (pieza técnica propia); test de Baréin día a día; previa "2027 en 10 claves"; ensayo del bot.
Marzo–julio: informe por carrera, bot en directo, seguimiento de la evolución de Honda (ronda 1 y la grande hacia Mónaco, ronda 8); 29 jul, Alonso cumple 46 (pieza de longevidad: puntuaría con 46 años, algo que no se ve desde Trintignant en 1964, a verificar entonces).
Agosto: balance de media temporada y lavado de cara de la web.
Septiembre–diciembre: cobertura especial del GP de España en Madrid (10–12 sep); cierre de 2027 con anuario y balance del primer año del proyecto.

Mejoras de la web en cola (una por semana, por orden): panel de Alonso vivo; tarjetas para compartir; archivo por etiquetas; RSS; página "En directo"; comparador de pilotos; telemetría con FastF1. Datos en JSON + comprobador: se hace en cuanto la tarea de web tenga escritura por git (son varios archivos y una Action; no es una mejora visible, así que no ocupa el turno semanal).
Hechas: 13 dic, página propia de cada Gran Premio de 2027 (#/gp-1 … #/gp-24: cuenta atrás, horario en hora peninsular, Alonso en esa carrera en 2026 con datos de F1.com, enlace para copiar y navegación entre rondas; enlazada desde la ficha del calendario; cuando haya resultado, se añade ahí con el enlace al informe; datos 2026 en el objeto G26 de index.html); 10 dic, horarios oficiales de 2027 en hora peninsular en el calendario (F1.com, 9 dic: Sprint, clasificación y carrera de los 24 GP, en la lista y en la ficha de cada GP, con hora local, marca de madrugón y filtro «Madrugones»; datos en el array HR de index.html, calculados con zoneinfo y los cambios de hora de 2027) y, de paso, medición por secciones en Vercel Analytics; 3 dic, horario por sesión con cuenta atrás (tarjeta "Próxima cita": estado de cada sesión en hora peninsular y, al acabar Abu Dabi, pasa sola al test del 24 feb); 9 dic, «Alonso contra todos» (#/alonso-vs: duelos de clasificación, carrera y puntos con los 14 compañeros, enlazada desde portada y panel de Alonso; tweet con gráfica y enlace publicado).

## 7. Sistema de tareas programadas

Existentes: diaria con recuperación (10:37–22:37), revisión semanal (domingo 21:43), reacciones y directos de Abu Dabi, informes 02 y 03 (7 dic), "Alonso contra todos" (9 dic). Corregido el 2 dic: todas las tareas de Abu Dabi, la diaria, los informes 02/03, "Alonso contra todos" y la revisión semanal llevan ya el dato base verificado (23 carreras, Baréin en Sepang, Arabia Saudí cancelada) y leen este plan. Además hay una tarea semanal de web (jueves 20:49) que audita y mejora. Cambiar un prompt de una tarea ligada al ordenador necesita la aprobación de Feleps. Una línea "diaria" en el registro solo vale si dice qué se publicó o por qué no; "lanzada" no cuenta.

## 8. Lo que necesito de Feleps

- Hecho: decidió seguir publicando en X desde su Chrome (plan B: API con la etiqueta "Automated" y unos 10 $ de crédito).
- Hecho el 2 dic: cuenta de GitHub vinculada y repositorio conectado a Claude en el chat.
- Actualización 13 dic: la tarea de web de hoy sí tenía el repo clonado y permiso de escritura (gh: push true), así que editó con git. Si una ejecución futura vuelve a decir que el repo no está autorizado, vale lo siguiente. Antes (comprobado el 10 dic): las tareas programadas no tienen escritura en el repo; el proxy dice que contravolante no está en los repositorios autorizados de la tarea. Arreglo: en un chat nuevo de claude.ai, pedir a Claude que añada el repositorio felipecennat21-svg/contravolante y que vuelva a crear desde ese chat las tareas que editan la web (como mínimo la semanal de web). Mientras tanto se edita desde su Chrome.
- Pendiente: portátil encendido con Chrome abierto y X iniciado, sobre todo el domingo 6 dic de 14:00 a 16:30 (hora de Madrid).
- Hecho: Vercel Web Analytics activo; correcciones de los prompts aprobadas y aplicadas.
- Opcional: dominio propio y 2FA en Vercel.
- Pendiente (14 dic): pausar la tarea de web duplicada del 2 dic (trig_0112…, «web, mejora semanal y auditoría», jueves 20:49) y dejar la del 11 dic, que es la que tiene git; decidir si se borran los 2 posts duplicados del 12 dic (13:42); y, si quiere que la revisión semanal suba archivos por git, volver a crearla desde el chat del proyecto con el repo añadido (hoy no tiene acceso al repo y sube por el navegador).
- Hecho el 6 dic: aprobó los cambios de la revisión semanal ("haz lo que veas necesario"). Recordatorio: una tarea programada no puede crear ni cambiar tareas sin que él lo apruebe en el chat.
- Opcional: si algún día se quiere FastF1 en lugar de OpenF1 (más histórico, antes de 2023), hace falta una cuenta de F1 guardada como secretos F1_USERNAME y F1_PASSWORD del repo; las pone él, nunca Claude.

## 9. Manual de operaciones

- Repo: github.com/felipecennat21-svg/contravolante, rama main; Vercel despliega solo en menos de un minuto.
- Editar sin acceso al repo: en el Chrome de Feleps abrir `/edit/main/index.html`, obtener el editor con `document.querySelector('.cm-content').cmTile.view`, aplicar sustituciones exactas comprobando que cada texto aparece las veces esperadas, y hacer commit (el mensaje lo rellena Copilot: seleccionarlo todo y reescribirlo).
- Comprobar producción: desde la propia web, `fetch('/?x='+Date.now(),{cache:'no-store'})` y buscar los textos nuevos (el shell no llega a vercel.app).
- Horarios 2027: en index.html, array HR (fecha, día y hora peninsular, hora y día local de Sprint, clasificación y carrera). Cuando F1.com publique libres y clasificación al Sprint, añadirlos ahí con la misma conversión (zoneinfo, Europe/Madrid). Ojo a Las Vegas (carrera el sábado local, domingo 05:00 en España) y México (31 oct, mismo día del cambio de hora).
- Probar la tarjeta de horarios en otro momento: añadir `?ahora=2026-12-05T14:20:00Z` a la URL (simula esa hora; sin el parámetro usa la hora real). Al preparar el siguiente fin de semana, cambiar el array `SES` y los textos de `prox-*` en index.html.
- Grafía: "Baréin" (Fundéu) en toda la web.
- Imagen a X cuando el PNG está solo en el contenedor (9 dic): dibujarla en canvas en una pestaña de contravolante.vercel.app (allí carga Fira Sans), copiarla al portapapeles con un botón pulsado con clic real (navigator.clipboard.write) y pegarla con Ctrl+V en el compositor de X, después del texto. La versión de referencia se genera igual con matplotlib en graficas/.
- Gráficas: matplotlib, 1600x900, fondo #0e1115, texto #ece8df, gris #9aa3ad, amarillo #ffb81c (Alonso), azul #338ced, eje desde cero, pie "Contravolante · contravolante.vercel.app".

## 10. Herramientas que aprovechar (el origen de todo esto)

Todo empezó como un experimento con las herramientas de Claude; el proyecto tiene que seguir exprimiéndolas, no solo usarlas. Regla: antes de hacer algo a mano, mirar si alguna de estas lo hace mejor o por sí sola.

- Git directo al repositorio (cuando la sesión lo tiene): cambios en varios archivos, revisión de diferencias y commits limpios en lugar de editar a ciegas en el navegador. Es el camino preferente para la web.
- Tareas programadas: el motor del día a día. Revisar cada semana cuáles fallan, cuáles se pueden fusionar y cuáles faltan.
- Claude in Chrome: publicar en X y leer métricas con la sesión de Feleps. Es la parte frágil (depende de su portátil); por eso el bot de carrera deja cola de borradores en el repo.
- GitHub Actions (gratuito): datos en directo, comprobador automático de cifras de la web y generación de gráficas sin depender del portátil. Es la base del bot completo.
- Datos abiertos: Jolpica (resultados y clasificaciones), OpenF1 (sesiones y vueltas) y FastF1 (telemetría y gráficas propias de Alonso, que es lo que no tienen los medios en español).
- Artefactos de claude.ai: copia pública de la web y futuras piezas interactivas; se sincronizan con index.html tras cada cambio importante.
- Skills propias: una skill "contravolante" con el control de calidad, la voz y el estilo de las gráficas, para que cualquier sesión nueva arranque con las mismas reglas (pendiente de que Feleps guarde la propuesta).
- Memoria de Claude: reglas fijas y decisiones de Feleps; el plan manda sobre ella si hay conflicto.
- Vercel Web Analytics: ya activo; la revisión semanal mide qué páginas se leen y ajusta la cola de mejoras.
- Conectores y plugins: cada trimestre, buscar si hay alguno útil (analítica de X, programación de publicaciones) antes de construirlo a mano.

## 11. Marca y diseño (decisión de gestión, 4 dic 2026)

Feleps me deja decidir cuándo y cuánto cambiar. Criterio: que todo suba de nivel sin que la marca parezca otra cada semana. La coherencia vale más que la novedad.

- Logo (rueda en C amarilla con flecha azul): se mantiene durante toda la temporada 2027. Es sencillo, se lee a tamaño pequeño y ya aparece en la web, el avatar y las gráficas. Solo se retoca si falla en pequeño o si la marca crece y lo pide.
- Banner de X e imagen para compartir (og.png): se renuevan en febrero de 2027, con la pretemporada y el nuevo coche de Alonso, y se revisan otra vez en agosto. Entre medias, nada de cambios sueltos.
- Gráficas: todas salen de graficas/estilo.py (mismo fondo, tipografía Fira Sans, amarillo para el protagonista, azul para el resto, marca y fuente en el pie). Un solo mensaje por gráfica. Tarjetas ya hechas: graficas/tarjeta_horarios.py. Cada trimestre se revisa el estilo en conjunto, no gráfica a gráfica.
- Web: una mejora visible por semana (tarea del jueves). El rediseño grande de la portada se decide como máximo una vez por trimestre y solo con datos de lectura delante.
- Lista de comprobación estética antes de publicar cualquier imagen: nada se solapa ni se corta, contraste legible en móvil, números alineados, ejes desde cero, sin logotipos ajenos, marca y fuente visibles.
- Pendiente de estrenar en febrero: avatar 400x400 y banner 1500x500 acordes a la temporada 2027.


## 12. Libres en los tweets (decisión de Feleps, 5 dic 2026)
En cada fin de semana de carrera se publica un tweet con gráfica por cada sesión de libres relevante (tras Libres 2 y tras Libres 3; en fin de semana Sprint, tras la única sesión de libres). Contenido: top 10 por diferencia con el mejor tiempo y Alonso resaltado, con una frase sobre qué anticipa para la clasificación. Script: graficas/tarjeta_libres.py. Datos solo de formula1.com/en/results/AÑO/races/ID/CIRCUITO/practice/N (comprobar que pone el año correcto: las búsquedas devuelven mucho resultado del año anterior) (basta esa fuente fiable). Los datos de libres no son rendimiento real (cargas de combustible y gomas distintas): decirlo cuando importe.

## 13. Referencia de contenido: @Nachez98 y datos por sectores/curvas (5 dic 2026)
Feleps pide: menos tabla de tiempos y más sectores, velocidades por curva y dónde rinde bien el Aston Martin; y le encanta el contenido de @Nachez98 (noticias de F1 al instante, especializado en Aston Martin y Alonso, 65 mil seguidores). Lo observado en su perfil: publica varias veces al día (el último con 38 min, otro con 1 h, otro con 3 h); tweets de 3-5 líneas cortas, cada una con un emoji delante, sin párrafos; titular con cita textual o dato directo; casi siempre foto o vídeo; hashtags #F1 y #AbuDhabiGP al final; cita la fuente (por ejemplo el @ del vídeo original); mucho Alonso, Honda y Aston Martin; reacción inmediata a lo que ocurre en pista. Lo que tomamos: ritmo (reaccionar rápido), formato de líneas cortas con un emoji guía, tema Alonso/Aston Martin/Honda, crédito de fuente. Lo que NO copiamos: textos, imágenes ni vídeos suyos o ajenos descargados y vueltos a subir (derechos); sí vale citar o repostear el post original, que muestra la imagen o el vídeo real con su autor, ni rumores sin etiquetar. Lo que nos diferencia: gráfica propia con dato verificado y sectores/curvas.
Datos por sectores y curvas: salen de telemetría (OpenF1: laps con duration_sector_1/2/3 y speeds, car_data, location), cerrada mientras hay sesión en vivo; se consulta desde el Chrome de Feleps después de cada sesión. Si no hay acceso, no se inventa: se publica lo verificable de F1.com.

### 13.1 Análisis de los últimos 127 posts de @Nachez98 (27 nov - 5 dic 2026, medido el 5 dic)
Solo "me gusta" (las visualizaciones no se pudieron leer de forma fiable); incluye una semana de GP de Catar, así que es un periodo con mucha actividad. Cadencia: 127 posts en unos 8 días, unos 15 al día (26 el domingo de carrera, 22 el 3 dic), repartidos de 7:00 a 23:00 hora de Madrid. Formato: 219 caracteres de media, 3 líneas; el 75 % sin etiqueta de apertura, el resto con ÚLTIMA HORA, ATENCIÓN, OFICIAL u OJO; #F1 en el 30 %; crédito de fuente visible solo en 7 posts. Medios: 82 con foto (media 1.449 likes, mediana 983), 31 con vídeo (media 3.880, mediana 1.501), 13 solo texto (media 447, mediana 190): sin imagen rinde mucho menos. Lo más virales (de 8.000 a casi 25.000 likes) son clips de personalidad y humor de pilotos y paddock, no noticias técnicas. Posts que mencionan a Alonso: 31, media 1.345 likes; los que no mencionan a Alonso ni a Aston: media 2.242; Aston/Honda: media 929. Datos y telemetría: prácticamente ninguno (la cita de Alonso sobre ganar segundos en curva y perder segundos en recta tuvo 1.360 likes). Conclusión: su audiencia premia vídeo y personalidad; el hueco que él no cubre es el análisis con dato por sectores y curvas.
Decisiones: (1) imagen en los posts principales siempre que sume (gráfica o clip propio, o foto o vídeo real citando o reposteando el post original); desde el 7 dic ninguna es obligatoria (reglas de Feleps); (2) etiqueta OFICIAL/ÚLTIMA HORA solo si es literalmente cierto; (3) crédito de fuente siempre, más que él; (4) probar clips animados propios (gráfica de sectores o de velocidad por curva en mp4) para ganar el efecto vídeo sin usar material ajeno; (5) volumen según §16 (todas las noticias importantes, mínimo dos al día, sin separación mínima ni tope diario); (6) el ángulo de Alonso "ganamos en curvas y perdemos en rectas" es nuestra serie de sectores.

## 14. Revisiones semanales

### Semana 1 (30 nov-6 dic, revisión del 6 dic)
- X: 33 publicaciones (incluidas respuestas), 1.629 visualizaciones, 14 interacciones (0,9 por cada 100 vistas). Seguidores: 4 (igual que el 2 dic; meta 100 el 24 feb). Analítica avanzada de X: de pago (Premium), no accesible.
- Por tipo (vistas medias): directos de carrera 132 (3 posts, solo texto); otros 53 (incluye el fijado, 160); vintage 43; gráficas de datos 40 (12 posts); encuestas 39; noticias 31; motor Honda 30. Interacción: casi nula en todo; vintage y encuesta algo mejor. Es una sola semana: nada es tendencia todavía. Hipótesis a vigilar: lo que va en directo (cuando la gente busca la carrera) multiplica las vistas.
- Calidad: la gráfica del Mundial de las 16:51 del 6 dic quedó desfasada por la sanción de 5 s a Norris (Russell 294, no 292; Norris 284, no 286). Corregido en respuesta al post a las 21:46. El 6 dic se publicaron 13 piezas propias, más del doble del tope de ~6 del plan (riesgo con X). Los directos de mitad y final y los posts de las 18:48 y 19:04 no dejaron línea en el registro.
- Tareas: diaria, web y Abu Dabi con run correcto. Cambios aplicados el 6 dic tras el OK de Feleps: (1) diaria reescrita con el estilo FastF1 (§15), datos finales de 2026, tope diario contado con with_replies, imagen obligatoria y corrección tras decisiones de comisarios; (2) formato nuevo a prueba: serie de los lunes 'Telemetría de hemeroteca' (desde el 14 dic). Además: informes 02/03 con telemetría y datos corregidos, y tarea nueva del test de Abu Dabi (8 dic, 19:12). Qué medir la semana que viene: vistas e interacción de los posts con telemetría frente a las gráficas de tiempos de la semana 1 (40 vistas de media).

### Semana 2 (7-13 dic, revisión del 14 dic)
- X: 91 publicaciones (34 propias y 57 respuestas a otras cuentas), 27.915 visualizaciones (semana 1: 1.629), 109 interacciones (0,4 por cada 100 vistas). Seguidores: 7 (4 el 6 dic; meta 100 el 24 feb: hacen falta unos 9 por semana y vamos a 3). Web (Vercel, 7-13 dic): 11 visitantes, 24 páginas vistas, 5 desde X (t.co); casi todo portada.
- Por tipo (vistas medias): respuestas a cuentas grandes 466 (mediana 332; 104 de las 109 interacciones; mejor: Italia 73 años sin campeón, 3.513 vistas y 60 me gusta; V8 en el hilo de SoyMotor, 684 y 12); vintage 46; noticias 43 (22 posts, mediana 35; las que citan el vídeo oficial, unas 70); gráficas de datos 40; motor Honda 36; informe 30; mito o realidad 17. Los posts propios siguen en 30-50 vistas, igual que en la semana 1: eso sí es tendencia (2 semanas, 60 posts). Las respuestas multiplican por 10 el alcance, pero casi no traen seguidores ni visitas a la web.
- Calidad: el 12 dic se publicaron 2 noticias duplicadas por dos sesiones de la diaria a la vez (siguen publicadas; borrar pide el OK de Feleps). Sin ventanas el 11 dic: sin diaria, sin búsqueda 2 y sin la encuesta del viernes. La revisión semanal del domingo 13 no corrió (se hizo a mano el lunes 14). Ningún error de dato publicado detectado.
- Tareas: diaria, respuestas, web y revisión con último run correcto; sigue la tarea de web duplicada (jueves 20:49): la creada el 11 dic (desde el proyecto) es la que tiene git; la del 2 dic sobra. Esta revisión no pudo pausarla: una tarea programada no puede cambiar tareas sin el OK de Feleps en el chat.
- Cambios para la semana 3 (máximo 2, en §18 porque la diaria lee el plan y su prompt no se puede tocar desde aquí): (1) las noticias con post original de cuenta oficial o medio grande salen como cita de ese post con nuestro dato, no como tarjeta suelta; (2) cada post propio con más de 100 vistas o cada respuesta con más de 500 se refuerza con una respuesta propia que lleve a la web o a la serie (embudo hacia el perfil). Qué medir: vistas medias de las noticias propias (hoy 43) y seguidores nuevos (hoy +3 por semana).
## 15. Estilo FastF1 y Action de telemetría (6 dic 2026)

Feleps lo ha pedido muchas veces y es lo que se iba a hacer desde el principio: publicaciones al estilo de las cuentas de datos (tipo Velocidad Total) hechas con telemetría, con nuestro diseño y voz. Formato: titular con emoji y dato directo, 3-5 líneas cortas con un emoji delante y una cifra concreta (km/h, décimas, curva), una línea de opinión marcada, a veces una pregunta, #F1 y el hashtag del GP; 1-4 gráficas por post. Mezcla 70 % datos, 30 % picante y humor. Referencias que le gustaron: «Alonso contra la pole» (mapa y traza) y «Alonso a 2,5 s de la pole».

Herramienta: Action 'Telemetría' (.github/workflows/telemetria.yml + graficas/telemetria.py). Se lanza a mano desde github.com/felipecennat21-svg/contravolante/actions/workflows/telemetria.yml ('Run workflow': anio, gp en inglés, sesion FP1/FP2/FP3/SQ/S/Q/R o T1-T3, piloto, rival o auto), tarda unos 2 minutos y deja en graficas/salida/<anio>-<circuito>-<sesion>/ traza.png (velocidad con curvas numeradas), sectores.png, punta.png (speed trap de la parrilla), mapa.png (minisectores ganados), ritmo.png (carrera) y datos.json con todas las cifras. Datos: OpenF1 (gratis, sin cuenta, desde 2023; llegan unos minutos después de cada sesión) y curvas de la API de MultiViewer. FastF1 3.10 exige cuenta de F1 para el live timing y por eso no se usa (ni en la Action ni en el contenedor, que no llega a las APIs de F1).
Truco: raw.githubusercontent.com cachea unos 5 minutos; para bajar lo recién generado, usar la URL con el SHA del commit del bot (sale en github.com/felipecennat21-svg/contravolante/commits/main.atom) o esperar.
Primera prueba (6 dic, carrera de Abu Dabi): Alonso contra Verstappen y contra Antonelli, correcta. Mejor vuelta de Alonso 1:29.172 frente a 1:28.226 de Antonelli: pierde 1,1 s en el sector 2 (las dos rectas largas) y gana 0,45 s en el sector 3; Antonelli más rápido en 18 de 25 minisectores.
Siguiente paso: lanzar la Action sola al acabar cada sesión de 2027 (cron en GitHub Actions) para tener las gráficas listas antes de que la tarea de reacción abra X.

## 16. Noticias: volumen y ritmo (decisión de Feleps, 6 dic 2026)

Se publican todas las noticias importantes, sean del tipo que sean (declaraciones, entrevistas, anuncios, fichajes, sanciones, decisiones FIA, técnica, calendario), con prioridad para Alonso, Aston Martin y Honda. Mínimo dos noticias de F1 al día: si no hay nada importante de Alonso/Aston/Honda, las dos más importantes de la parrilla. Dos búsquedas hiperprofundas al día (pasada 1 por la mañana, pasada 2 desde las 19:37). Sin separación mínima entre publicaciones ni tope diario (decisión de Feleps, 7 dic 2026: carta blanca para publicar todo lo que valga la pena); programar con tareas de un solo disparo es opcional, nunca entre las 0:00 y las 9:00. El rigor no cambia: fuente citada, cifras con una fuente fiable, rumor etiquetado, nada repetido; imagen en cada post principal (gráfica propia cada vez más currada, o foto o vídeo real citando o reposteando el post original).

## 17. Aprendizajes de X

- 2026-12-06: Tras la carrera arrasan las citas textuales con vídeo de las cuentas de noticias: Fórmula Directa, «Antonelli CARGA contra Alonso», 488.000 vistas y 2.000 me gusta; Alonso sobre Cámara, 210.000 vistas. El gancho es un verbo fuerte en mayúsculas más la cita entre comillas. Nuestro post con esa misma cita (17:48) no lo usaba: en los titulares de declaraciones, verbo fuerte y cita literal, sin exagerar lo que se dijo.
- 2026-12-06: Nachez98 («LE DIO REBUFO A VERSTAPPEN», 19:21, 2.000 me gusta, 200.000 vistas) gana dando la vuelta a la polémica a favor de Alonso. Nuestro hueco es meter en esos hilos el dato que nadie pone (sectores y speed trap de OpenF1). Primeras 3 respuestas con dato: medir en la siguiente pasada si traen vistas, me gusta o seguidores.
- 2026-12-07: La mañana después del final de temporada, lo que más mueve en X en español es humor y despedidas, no noticias: meme de @AlertaF1 (972 me gusta, 23.000 vistas en la noche) y el adiós a 2026 de @Nachez98 (857 me gusta, 18.000 vistas). Los posts de medios con enlace (Marca, Motor.es) se quedan en 100-250 vistas en su primera hora: el enlace con tarjeta no tira; nuestra tarjeta propia sigue siendo la apuesta.
- 2026-12-07: Respuestas en hilos ya muertos (la nuestra a @alex_mdrz10 a las 9:26: 11 vistas) no dan nada; mejor responder en la primera hora de un post de cuenta grande, como hace la tarea horaria.
- 2026-12-07: Las respuestas con dato curioso o de humor ligero a posts grandes recién publicados son lo que más rinde hoy: la de Italia/Kimi a las 16:13 suma 25 me gusta. Krack: Nachez98 publicó el «OFICIAL» a los 4 min del post del equipo (11:34) y su seguimiento «es solo el principio» rozó 870 me gusta; nosotros llegamos 7 h tarde. Las noticias oficiales de Aston Martin hay que darlas en cuanto salen (la tarea horaria debe avisar si ve una).
- 2026-12-07: En X, escribir siempre el texto antes de subir la imagen y comprobar el texto del cuadro antes de Postear: el post de Audi salió cortado y hubo que borrarlo y repetirlo.
- 2026-12-08: La respuesta con dato histórico a un post grande de la noche anterior (Italia lleva 73 años sin campeón, en el hilo del título de Antonelli) es nuestra pieza más viral hasta hoy: unos 40 me gusta y un repost en 12 h, más que cualquier post propio. Seguir buscando el dato histórico redondo en los hilos de cuentas grandes durante su primera hora.
- 2026-12-08: El debut de Boya mueve a la audiencia en español desde primera hora: Nachez98 (foto, «Pues lo ha hecho») 183 me gusta y 4.000 vistas en 36 min; el vídeo oficial de Aston Martin, 134 me gusta en 1 h. Para noticias de Aston con material oficial, citar el post del equipo (foto o vídeo real) en cuanto sale, sin esperar a la gráfica.
- 2026-12-08: La noticia de la noche fue el derecho de revisión de McLaren: Fórmula Directa lo dio con «ÚLTIMA HORA» y mayúsculas («SOLICITUD DE REVISIÓN») a las 21:07, 160 me gusta y 8.000 vistas en una hora; nosotros salimos 1 h 45 min después con tarjeta propia (constructores y precedentes). En sanciones y recursos el valor nuestro es el «qué pasa si prospera» con números, pero hay que llegar en la primera hora: la búsqueda 2 debe mirar X antes que la prensa.
- 2026-12-09: Los horarios oficiales de 2027 los dio @Nachez98 hacia las 13:30 con tabla adaptada a varios países (unos 570 me gusta y 59.000 vistas en 9 h); nosotros salimos a las 22:50. Los anuncios de calendario y horarios son de los posts de servicio que más rinden y no caducan en horas, pero hay que darlos en la primera hora: la tarea horaria y la pasada 1 deben mirar formula1.com/latest y la FIA en cuanto haya documento. Nuestro ángulo: tarjeta propia en hora peninsular con madrugones y noches marcados.
- 2026-12-09: Si el texto del tweet lleva un dominio (p. ej. F1.com) X lo convierte en enlace de 23 caracteres y puede pasar de 280: citar la fuente con palabras ('según la F1') y el dominio solo en la tarjeta.
- 2026-12-10: El V8 de 2030 lo dieron @fia («Confirmado ✅», 12:06, 23.000 me gusta y 780.000 vistas en 6 h) y @Nachez98 a los pocos minutos; nosotros, a las 19:06. Las decisiones del Consejo Mundial tienen fecha conocida de antemano: la pasada 1 debe mirar fia.com/news en cuanto acaba la reunión y salir en la primera hora con la tarjeta ya medio hecha.
- 2026-12-10: En X, cada salto de línea del cuadro cuenta más de lo que parece: un texto de unos 250 caracteres con 3 líneas en blanco dio −10 en el contador. Para meter 5 líneas con emoji, una sola línea en blanco (tras el titular) y titulares cortos; comprobar siempre que desaparece el aviso «Actualiza a Plus».
- 2026-12-10: No escribir con la acción type sin confirmar antes que el foco está en el cuadro (document.activeElement): las letras sueltas son atajos de X (l = me gusta, t = repostear). Esta vez no pasó nada, comprobado.
- 2026-12-10: TKO-F1: @Nachez98 lo dio como «🚨 BOMBAZO» hacia las 19:17 sin mencionar el desmentido de TKO (108 me gusta en 27 min); el anuncio oficial de Wheatley le dio 692 y el organigrama nuevo de Aston 461. Lo oficial de Aston sigue siendo lo que más tira; nuestro hueco en rumores es dar la fuente y el desmentido en la misma pieza, sin perder la primera hora.
- 2026-12-10: El esquema técnico propio (push-rod frente a pull-rod) llega 1 h después de SoyMotor (que lo dio sin imagen explicativa, 45 me gusta en 46 min): en noticias técnicas, salir con el esquema en menos de 30 min o no aporta frente al texto.
- 2026-12-12: La FIA rechazó la revisión de McLaren el sábado por la mañana y @SoyMotor y @Nachez98 lo dieron hacia las 10:40 («CONFIRMADO» / «OFICIAL» y la FIA en mayúsculas); nosotros, a las 13:55, porque ninguna ventana corrió antes. Las decisiones con fecha anunciada (audiencias, Asambleas FIA, galas) deberían dejar una tarea de un solo disparo para esa mañana. En la gala, lo que más corre en la primera hora es la ausencia (Verstappen, 3.000 vistas en 20 min en Fórmula Directa) más que los premios menores.
- 2026-12-12: El compositor de X ya no es contenteditable sino un <textarea>: el pegado con ClipboardEvent falla; funciona fijar el valor con el setter nativo de HTMLTextAreaElement y lanzar un evento 'input' (en el post y en las respuestas). Comprobar después que el botón Postear no está deshabilitado y que el contador no sale en rojo.
- 2026-12-12 (búsqueda 2): En la gala de la FIA lo que corre es el material oficial: el vídeo de @fia con Antonelli recogiendo el trofeo (14:34) iba por 127.000 vistas y 2.000 me gusta a las 19:40, y el de @F1 con Antonelli entregando los premios de karting, 78.000 vistas y 840 me gusta en 38 min. Nosotros citamos el vídeo de @fia 5 h después: en galas y actos con hora conocida, citar el vídeo oficial en su primera hora con 4 líneas de datos ya preparadas.
- 2026-12-12: Ojo con las crónicas escritas antes del acto: Sky Sports decía que Verstappen asistió a la gala y RacingNews365, Crash y PlanetF1 que no viajó. En actos en directo, comprobar con al menos el medio que lo cuenta tras el acto y atribuir la cifra o el hecho dudoso.

- 2026-12-13: La exclusiva de The Guardian sobre Aston Martin y Ondas (8:02 UTC) la dio @Nachez98 hacia las 9:45 con «🚨 ÚLTIMA HORA» y el verbo en mayúsculas (DIMITIDO): 820 me gusta y 60.000 vistas en 1 h; Fórmula Directa y SoyMotor la siguieron en 30-40 min. Nosotros, a las 10:43, con tarjeta de línea de tiempo y la fuente en el titular. Las exclusivas de la prensa británica del domingo salen de madrugada: la pasada 1 del domingo debe mirar X y The Guardian/The Times antes que nada.
- 2026-12-13: Honda expuso el RA626H en Tokio (Honda Racing Season Finale, Roppongi Hills) y Fórmula Directa lo dio con tono burlón («el motor con el que han hecho el ridículo»): 117 me gusta y 11.000 vistas en 1 h. En la audiencia española el picante sobre Honda tira; nuestro hueco en esos hilos es el dato frío (7 puntos en 23 carreras, plan de dos pasos para 2027).
- 2026-12-13 (búsqueda 2): Domingo sin carrera: lo que se mueve es el seguimiento de la exclusiva de la mañana. @Nachez98 dio el «TRES empleados» de Motorsport Italia a los 11 min de publicarse (19:07); nosotros, a los 30 min, como respuesta a nuestro post de Ondas, que llevaba solo 37 vistas en 9 h. Las actualizaciones encadenadas no rescatan un post sin tracción: si el seguimiento trae dato nuevo, mejor post propio citando el original.
- 2026-12-13: SoyMotor convirtió la entrevista de Tombazis a Motorsport.com en «AS BAJO LA MANGA» con mayúsculas (79 me gusta y 7.000 vistas en 1 h) y el vídeo-resumen de la temporada de @F1 hizo 111.000 vistas en 1 h. Para las noticias FIA de fin de semana, citar nuestro propio post previo con tarjeta (V8 del 10 dic) da imagen sin hacer gráfica nueva.
- 2026-12-14: Vasseur dimite (comunicado de @ScuderiaFerrari a las 10:13, 3,6 M de vistas y 61.000 me gusta en 8 h). @SoyMotor lo dio como «🚨OFICIAL … DIMITE» (360 me gusta) y @Nachez98 vivió del seguimiento durante todo el día: el ciclo de 4 años de Arrivabene, Binotto y Vasseur, L'Équipe sobre Hamilton-Leclerc y la carrera por el sustituto (400-520 me gusta cada uno). Nosotros salimos 8 h tarde porque la primera ventana con portátil fue la de las 16:37: en bombazos de lunes por la mañana el valor ya no es la noticia sino el dato que falta (545 puntos, 2.ª de constructores, último título en 2008).
- 2026-12-14: Primera TELEMETRÍA DE HEMEROTECA (Mónaco 2023, 3 gráficas): medir vistas frente al estilo FastF1 de Abu Dabi. La Action con datos de 2023 tardó unos 3 min en cola y 44 s en correr; la traza superpone las etiquetas de curvas muy juntas (13-14, 15-16): mejorar telemetria.py para separarlas.
- 2026-12-14: La tarea horaria de respuestas y la diaria contestaron al mismo post de @F1 con un minuto de diferencia. Antes de responder a un post grande, mirar with_replies de los últimos 10 minutos.
- 2026-12-14 (búsqueda 2): Watanabe y Orihara (HRC) sobre Alonso y Stroll salieron en Tokyo Sports a las 5:15 hora de Japón (21:15 del domingo en Madrid); @Nachez98 lo dio a las 19:05 del lunes (171 me gusta y 7.000 vistas en 40 min) y nosotros a las 19:40 con tarjeta de citas traducidas del original. Las respuestas a Nachez son casi todas burla a Honda («ganar a las canicas»). Para Honda, la pasada 1 debe mirar la prensa japonesa (Tokyo Sports, as-web.jp, f1-gate) de madrugada: llegamos 14 h después del original.
- 2026-12-14: En la encuesta, al pulsar el selector de duración con la lista de hashtags abierta, X cambió #F1 por #F1estaCeleste y el texto pasó del límite. Cerrar la sugerencia haciendo clic en el texto antes de tocar cualquier otro control y releer el valor del cuadro justo antes de Postear.

## 18. Reglas operativas de la revisión semanal (14 dic 2026; las aplican todas las tareas)

1. Antiduplicados: justo antes de pulsar Postear, volver a mirar x.com/contravolantef1 (pestaña Posts) y la vista del registro en github.com. Si la noticia ya está, no se publica. (Incidencia del 12 dic: dos sesiones de la diaria a la vez publicaron dos noticias dobles.)
2. Series perdidas: si una serie fija no salió su día (por ejemplo la encuesta del viernes 11 dic), se hace en la primera pasada del día siguiente, salvo que caduque.
3. Prueba de la semana 3 (14-20 dic): las noticias con post original de una cuenta oficial (equipo, @F1, @fia) o de un medio grande salen como cita de ese post con nuestras 3-5 líneas de dato; la tarjeta propia, solo si aporta un dato que no está en el original. Se mide contra las 43 vistas medias de las noticias de la semana 2.
4. Prueba de la semana 3: embudo. Cuando una respuesta nuestra pase de 500 vistas, o un post propio de 100, se añade una sola respuesta propia con el siguiente dato y una invitación al perfil o a la sección de la web que venga a cuento (sin enlaces en respuestas a desconocidos; el enlace va en nuestro propio hilo). Se mide en seguidores nuevos por semana (semana 2: +3).
