# MyCamIsAlive

**Tu cámara ya ve tu casa. Dale personalidad.**

[Read in English](README.md) · **Español**

<p align="center">
  <img src="docs/images/panel-home.jpg" alt="Panel de casa de MyCamIsAlive con vista previa de la habitación, botones de modo Compañía, Guardián y Privacidad, chat por voz o texto y actividad del día" width="860" />
  <br/>
  <sub><i>El panel de casa integrado en tu wifi doméstica: vista en directo, modos en un toque, chat por voz y texto, y resumen de hoy (mostrado con una imagen de muestra).</i></sub>
</p>

Tu cámara motorizada pasa el día en una estantería vigilando el salón sin hacer nada con lo que ve. MyCamIsAlive la convierte en una pequeña presencia con carácter propio en casa: se gira hacia quien la llama, conversa en tiempo real, juega con la familia, cuida de la casa y llega a conocer a su gente — solo si esa gente quiere.

MyCamIsAlive es libre y de código abierto, con licencia MIT. Funciona en un ordenador o servidor de tu casa usando tus propias cuentas de IA (o modelos locales, o sin ninguna IA en modo mascota). Sin suscripciones, sin anuncios y sin nube de MyCamIsAlive.

> [!NOTE]
> **Demo real con cámara próximamente.** Las capturas de esta página muestran la interfaz web real del panel de casa con datos de muestra. El primer vídeo mostrará una cámara real girándose hacia la persona que la llama, respondiendo, jugando y vigilando — sin vídeo generado.

---

## Imagina un día en casa

<table>
<tr>
<td width="33%" valign="top">
<b>Una tarde tranquila en el sofá</b><br/><br/>
Di su nombre y se girará para mirarte. Charla con naturalidad, interrúmpela a media frase o pídele que recuerde algo. Los recuerdos personales se quedan en tu ordenador y solo se comparten con esa persona y el dueño.
</td>
<td width="33%" valign="top">
<b>Rato de juego en el salón</b><br/><br/>
Empieza <i>Luz roja, luz verde</i> o <i>Las estatuas</i> con la voz o desde el panel de casa. La cámara hace de árbitro: se da la vuelta, canta las luces, gira de golpe y pilla a quien siga moviéndose.
</td>
<td width="33%" valign="top">
<b>Al llegar a casa tras todo el día fuera</b><br/><br/>
Pregunta <i>«¿Ha pasado algo hoy?»</i> y te repasa lo que notó: un ruido fuerte por la tarde, una lámpara encendida, alguien a la vista a las 15:12 — sin crear perfiles de desconocidos entre visitas.
</td>
</tr>
</table>

---

## Qué puede hacer

### Se gira hacia ti y mantiene una conversación de verdad

Mira hacia la cámara o llámala por su nombre (Mochi por defecto, o el nombre que tú elijas). Busca tu cara, gira hacia ti y habla por el propio altavoz de la cámara con el modelo de voz en tiempo real que elijas: turnos rápidos, más de 70 idiomas con razonamiento opcional o conversación continua dúplex que sigue escuchando mientras habla. Casi 30 gestos de cabeza, emociones y sonidos procedurales le dan lenguaje corporal más allá de las palabras, y las conversaciones largas siguen más allá del límite de sesión de cada proveedor.

Con `--proactive-vision` en los modelos compatibles de Gemini Live o con OpenAI GPT-Live 1.2 por WebRTC, también puede ir mirando la habitación durante una conversación abierta (hasta un fotograma por segundo) y hacer un comentario breve cuando cambia algo relevante, pausándose en cuanto desactivas el envío de imágenes.

### Juega — incluso sin ninguna IA

El modo mascota no necesita ninguna clave de API ni envía nada a la nube. La cámara te saluda cuando entras, se asoma a lo que se mueve, bosteza cuando se aburre y da las buenas noches cuando se apagan las luces, con sonidos procedurales y un balbuceo único para su nombre. Cuando en casa apetezca jugar, lanza **Luz roja, luz verde** (el escondite inglés de toda la vida) o **Las estatuas** desde la CLI, con la voz o desde el panel de casa.

<p align="center">
  <img src="docs/images/panel-play.jpg" alt="Pantalla Jugar de MyCamIsAlive con tarjetas de Luz roja, luz verde y Las estatuas, selector de rondas, opción para los pequeños y elección de cámara" width="660" />
  <br/>
  <sub><i>Elige juego, ajusta las rondas, activa el margen extra para los más pequeños y deja que la cámara haga de árbitro.</i></sub>
</p>

### Cuida de la casa

Activa la observación del modo Guardián (`--mind`) y un modelo de visión revisa la habitación periódicamente: cambios de luz, el amanecer, ruidos fuertes, una lámpara olvidada encendida y si quien entra es alguien de casa o un desconocido. Un barrido panorámico crea un mapa con sitios con nombre, así que *«mira la puerta»* apunta de verdad a la puerta. Si activas las alertas, envía avisos cortos de texto — nunca fotos. Es un compañero atento, no un sustituto de una alarma de seguridad.

<p align="center">
  <img src="docs/images/panel-today.jpg" alt="Pantalla Hoy de MyCamIsAlive con el resumen de la noche y la línea temporal de eventos en casa" width="660" />
  <br/>
  <sub><i>Resumen tranquilo de la noche y diario cronológico de lo que ha pasado hoy en casa.</i></sub>
</p>

### Un panel de casa para toda la familia

`mycamisalive start` sirve una página privada en la wifi de tu casa para móviles, tabletas y portátiles — sin instalar ninguna app. Empareja cada dispositivo una vez con un código QR para ver la imagen en directo, qué hace la mascota, el resumen del día, los juegos, los interruptores de privacidad de cada persona y una rutina semanal. El dueño lo ve todo; el resto de la familia ve Inicio, Hoy, Jugar y sus propios ajustes.

| Modo | Qué hace la cámara |
| --- | --- |
| **Compañía** | Personalidad completa: se gira hacia quien la llama, conversa, sigue caras, juega y reacciona a la habitación. |
| **Silencio** | Se mantiene tranquila y quieta; solo responde cuando alguien la llama por su nombre (requiere reconocimiento de voz local). |
| **Guardián** | Vigila la casa en silencio, anota sucesos relevantes y envía alertas breves de texto si las activas — sin charla ociosa. |
| **Privacidad** | Deja de escuchar y mirar, agacha la cabeza y tapa el objetivo en las cámaras Tapo compatibles. |

<p align="center">
  <img src="docs/images/panel-routine.jpg" alt="Pantalla Rutina de MyCamIsAlive con el horario semanal por colores para Compañía, Guardián y Silencio y el modo fuera unos días" width="680" />
  <br/>
  <sub><i>Configura tu rutina semanal una vez, cambia de modo a mano en un toque o activa «Me voy unos días» antes de un viaje.</i></sub>
</p>

### Conoce a su gente — siempre bajo sus reglas

Cada persona se registra por sí misma antes de que MyCamIsAlive la reconozca. Cualquiera puede ver y borrar lo que recuerda sobre ella, y desactivar el reconocimiento facial, el seguimiento o el aprendizaje por persona, por lugar o para todos. La cara o la voz de un desconocido se compara en local y se descarta, sin enlazar visitas. Lo que se dice en un lugar se queda en ese lugar, y un PIN del dueño protege los ajustes sensibles del panel y mirar otras habitaciones o lugares.

<p align="center">
  <img src="docs/images/panel-family.jpg" alt="Pantalla Familia de MyCamIsAlive con interruptores por persona para Reconocerme, Recordar cosas sobre mí y Seguirme con la mirada" width="660" />
  <br/>
  <sub><i>Interruptores de consentimiento por persona, acceso directo para ver o borrar recuerdos y cero retención para invitados.</i></sub>
</p>

### Varias cámaras, una casa — y abierto a tu propia IA

Varias cámaras de un mismo lugar funcionan juntas como una sola mascota cuya conversación te sigue de una habitación a otra. ¿Quieres un cuerpo de escritorio con más nitidez? Conecta una **DJI Osmo Pocket 3 por USB** como webcam y micrófono junto con un altavoz Tapo. Y si te gusta trastear, MyCamIsAlive incluye la CLI completa y un servidor MCP para que **Claude Code, Codex, Claude Desktop o Grok Build** usen la cámara directamente como cuerpo.

---

## Cómo funciona

```mermaid
flowchart LR
    cameras["Cámara(s) de casa<br/>Tapo C210 / C200<br/>(o Pocket 3 USB + altavoz Tapo)"] <-->|"vídeo, micro, altavoz,<br/>giro e inclinación (LAN)"| computer["Tu ordenador en casa<br/>MyCamIsAlive + Opticnerve<br/>(visión, STT, memoria, panel)"]
    phones["Móviles y tabletas de casa<br/>Panel de casa (HTTPS LAN)"] <-->|"modos, diario,<br/>juegos, privacidad"| computer
    computer <-->|"voz / mente / MCP<br/>(tus cuentas o local)"| ai["La IA que elijas<br/>Gemini Live, ElevenLabs/Claude,<br/>GPT, xAI, Ollama"]
```

La cámara es el cuerpo; tu ordenador ejecuta en local los sentidos, el reconocimiento facial, la transcripción de voz, la memoria, el mapa de la casa y el panel; el modelo de IA que elijas es el cerebro. Puedes cambiar de proveedor de voz o de visión sin tocar tus cámaras, tu memoria ni tu configuración.

---

## Elige tus cerebros

| Función | En la nube (con tu propia cuenta) | En local en tu equipo |
| --- | --- | --- |
| **Voz en tiempo real** | Gemini Live (`gemini-4-live`, `gemini-live-1`, `gemini-live-duplex-1`), OpenAI GPT-Live (`gpt-live-1.2`, `gpt-live-1.1`), ElevenLabs Agents (Claude, GPT, Gemini…), OpenAI Realtime, xAI | El modo mascota, casi 30 gestos y la voz procedural no necesitan IA |
| **Mente interior (Guardián)** | Tu plan de ChatGPT (`chatgpt login`), OpenAI, Anthropic, Gemini | Modelos de visión en Ollama |
| **Oído y control de eco** | ElevenLabs, OpenAI, Deepgram | Whisper (CPU o GPU NVIDIA) + limpieza opcional `aec-nvidia` en Windows con RTX |
| **Visión, caras y memoria** | — | Siempre en local: movimiento, caras YuNet, reconocimiento ArcFace, memoria SQLite y mapa de la casa |

Consulta [Cerebros](docs/brains.md), [Oído](docs/hearing.md) (en inglés) y las [opciones de voz Gemini](docs/getting-started.md#gemini-voice-and-optional-observations) para ver capacidades y configuración de cada modelo.

---

## Tu privacidad y notas honestas

- **Prioridad local no significa sin conexión.** Las plantillas de caras, los recuerdos y el mapa de la casa se quedan en tu ordenador, pero los proveedores de voz y de IA que actives reciben el audio, las imágenes solicitadas y las instrucciones que necesitan para trabajar.
- **Personas de paso.** Las caras y voces desconocidas se comparan en local y se descartan sin relacionar visitas. Las panorámicas de la casa (activas por defecto con `--mind chatgpt`; desactívalas con `--no-house-scan`) y los clips de sonido opcionales (`--keep-sounds`) pueden incluir a otras personas presentes — revisa la [guía del hogar](docs/home-guide.es.md).
- **Mantenlo todo en tu red local.** Nunca expongas a internet RTSP, ONVIF, go2rtc, servidores de voz, Ollama ni el panel de casa (puerto 8470). Las contraseñas y claves de API se piden sin mostrarlas y viven fuera del repositorio.
- **Estado real de validación.** Los flujos base de cámara, audio y voz en directo en Tapo C210/C200 están probados en hardware real. El panel de casa, los juegos, la receta de Docker y las combinaciones más nuevas con Gemini Live 1, Duplex 1 y GPT-Live 1.2 por WebRTC / `aec-nvidia` cuentan por ahora con pruebas offline o sintéticas y tienen pendientes las pruebas atendidas con cámara real. En ensayos sintéticos con cámara simulada, Duplex omitió a veces la acción solicitada: comprueba el estado real de la cámara antes de fiarte de una respuesta hablada. Más detalle en [primeros pasos](docs/getting-started.md#gemini-voice-and-optional-observations).

---

## Empieza

### Qué necesitas

- Una **TP-Link Tapo C210 o C200** (los modelos probados) con una **Cuenta de la cámara** creada en la app Tapo (*Settings → Advanced Settings → Camera Account*; en algunos firmwares también *Third-Party Compatibility*). Otras cámaras ONVIF motorizadas pueden mirar y moverse, pero hablar por el altavoz de la cámara solo funciona con cámaras Tapo.
- Un ordenador o servidor doméstico en la red local de la cámara con **Python 3.11+**, [uv](https://docs.astral.sh/uv/) y **ffmpeg 5.1+** (también se incluyen Dockerfile y `compose.yaml`).
- La contraseña de tu cuenta TP-Link si quieres que MyCamIsAlive hable por el altavoz de la cámara.
- Opcional: tu propia cuenta en un proveedor de voz o visión compatible (Gemini, ElevenLabs Agents, OpenAI, xAI) o Ollama en local. Pagas directamente a tus proveedores.

### Instálalo y despiértalo

Instala la versión 0.1.0 desde GitHub, sigue el asistente y despierta tu cámara:

```bash
uv tool install "mycamisalive @ https://github.com/jordicor/mycamisalive/archive/refs/tags/v0.1.0.zip"
mycamisalive setup                       # asistente: cámara, idioma, personalidad y nombre
mycamisalive setup --hearing             # reconocimiento de voz local (Whisper)
mycamisalive secrets set GEMINI_API_KEY  # entrada oculta, guardada fuera del repo
mycamisalive doctor --live               # revisa cada pieza e indica cómo arreglar lo que falte
mycamisalive go2rtc install
mycamisalive go2rtc start
mycamisalive models fetch face-yunet     # detector local de caras para el modo vivo por defecto
mycamisalive start --provider gemini
```

¿Prefieres Docker? La [guía de primeros pasos](docs/getting-started.md#docker-compose) incluye el despliegue completo con Docker Compose.

### Empareja tu móvil con el panel de casa

Con `mycamisalive start` en marcha, empareja el móvil del dueño desde tu ordenador:

```bash
mycamisalive panel pair --owner TU_NOMBRE
```

Muestra un enlace HTTPS de tu red local, un código de un solo uso y un código QR. Como el panel crea su propio certificado local, el navegador avisa en la primera visita; continúa a la dirección indicada. A partir de ahí, el panel de casa cubre los modos diarios, rutinas, juegos y permisos de la familia.

---

## Documentación

- [Primeros pasos](docs/getting-started.md): instalación, Docker Compose, emparejamiento del panel y opciones de Gemini Live (en inglés).
- [Guía del hogar](docs/home-guide.es.md) ([in English](docs/home-guide.md)): el manual completo para convivir con MyCamIsAlive.
- [Hardware](docs/hardware.md): cámaras probadas, altavoces y notas de firmware (en inglés).
- [Cerebros](docs/brains.md) y [Oído](docs/hearing.md): proveedores de voz, modelos locales, palabras de activación y control de eco (en inglés).
- [Personalización](docs/customizing.md): personalidades, gestos, comportamientos y sonidos (en inglés).

MyCamIsAlive es un pequeño paquete de Python fijado a Opticnerve v0.3.0. [Opticnerve](https://github.com/jordicor/opticnerve) es el motor abierto que conecta los ojos de una cámara con cerebros de IA, y [Jibwing](https://github.com/jordicor/jibwing-ai-cameraman-for-solo-creators) usa el mismo motor como operador de cámara con IA para creadores en solitario. Un producto es un enfoque, no un muro de pago: nada del motor queda bloqueado.

---

## Licencia y contribuciones

MIT. Los modelos descargados y las dependencias de terceros mantienen sus propias licencias: YuNet es MIT, y el modelo opcional de reconocimiento ArcFace `buffalo_l` solo admite uso no comercial (consulta [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)). MyCamIsAlive es un proyecto independiente, sin relación con TP-Link ni con DJI y sin su respaldo.

Los errores, las ideas y las historias de hogares reales son bienvenidos en [issues](https://github.com/jordicor/mycamisalive/issues), igual que los pull requests.

---

## Quién está detrás

**Un laboratorio de OjoCentauri.** OjoCentauri es la división de IA de Acerting Art Inc., con sede en Florida. MyCamIsAlive es obra de [Jordi Cor](https://jordicor.com), el creador detrás de Acerting Art en YouTube (más de 433.000 suscriptores y más de 318 millones de visualizaciones) y ex consultor YouTube Certified que trabajó con más de 30 canales, entre ellos el del FC Barcelona. MyCamIsAlive y Jibwing nacen de una misma idea: una sola mente de IA que puede vivir en muchos cuerpos de cámara.

Sigue el desarrollo y la primera demo real: [YouTube](https://youtube.com/@JordiCor) · [LinkedIn](https://www.linkedin.com/in/jordicor/) · [X](https://x.com/jordicor)

Más del laboratorio: [GranSabio](https://gransabio.jordicor.com), además de Aurvek, Axiotheon, KatariShoji y Atagia en [jordicor.com](https://jordicor.com).
