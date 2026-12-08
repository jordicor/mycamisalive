# MyCamIsAlive

**Tu cámara ya ve tu casa. Dale personalidad.**

[Read in English](README.md)

Tu cámara motorizada vigila el salón todo el día y no hace nada con lo que ve. MyCamIsAlive le da personalidad: un pequeño personaje que se gira hacia quien lo llama. Conversa, juega, cuida de la casa y llega a conocer a su gente, si esa gente quiere.

MyCamIsAlive es libre y de código abierto, con licencia MIT. Funciona en un ordenador de tu casa con cuentas de IA a tu nombre. Sin suscripción al producto, sin anuncios y sin nube de MyCamIsAlive.

> **Demo real próximamente.** El primer vídeo mostrará una cámara real girándose hacia la persona que la llama, respondiendo, jugando y vigilando. No tendrá imágenes generadas, y este espacio seguirá vacío hasta que se grabe.

## ¿Te suena?

- **Llegas a casa y te preguntas qué ha pasado mientras no estabas.** «¿Ha pasado algo hoy?» MyCamIsAlive te cuenta lo que notó: un ruido fuerte por la tarde, la lámpara que se quedó encendida, alguien a la vista a las 15:12. No crea identidades ni recuerdos sobre desconocidos entre visitas.
- **Los niños quieren jugar y a ti ya no se te ocurre nada.** Al iniciar luz roja, luz verde desde la CLI, la cámara hace de árbitro: se gira, canta las luces y vigila quién se mueve, como en el escondite inglés de toda la vida. También juega a las estatuas.
- **Una tarde tranquila, un poco de compañía.** Di su nombre desde el sofá y se girará para mirarte. Charlará contigo y recordará lo que decidas contarle. Los recuerdos personales se quedan en tu ordenador y solo se comparten con esa persona y el dueño; los de la casa y la mascota pueden compartirse dentro de su lugar.

## Lo que hace

- **Mira, escucha y habla.** Responde cuando la llamas, busca una cara, orienta la cámara hacia ella y conversa con el proveedor de voz que elijas.
- **Tiene lenguaje corporal.** Gestos, expresiones, paquetes de personalidad y sonidos procedurales le dan carácter más allá de las palabras.
- **Cuida de la casa.** Se fija en la luz, el amanecer, los ruidos fuertes o una lámpara encendida, y distingue a su gente de los desconocidos. Es un compañero atento, no un sustituto de una alarma.
- **Juega.** Comportamientos de mascota y juegos como luz roja, luz verde o las estatuas: pídele jugar, o empieza uno desde el panel de casa.
- **Se fija mientras conversáis.** La visión proactiva opcional de Gemini 4 Live permite hacer una observación útil sin esperar otra pregunta. Comparte imágenes periódicas solo durante una conversación abierta; puedes desactivar el envío de imágenes. Implementado y probado con dispositivos simulados; falta la prueba real con Gemini 4.
- **Conoce la casa.** Mantiene un mapa con lugares con nombre, así que «mira la puerta» significa algo. El modo con `--mind chatgpt` guarda una panorámica por defecto; `--no-house-scan` desactiva ese recorrido.
- **Conoce a su gente, con consentimiento.** Cada persona se registra por sí misma para que MyCamIsAlive la reconozca. Cualquiera puede ver y borrar lo que guarda sobre ella. Cada capacidad se puede desactivar por persona, por lugar o para todos, y lo que se dice en un lugar se queda allí.
- **Varias cámaras, un lugar.** Las cámaras de un mismo lugar funcionan juntas como una sola mascota.
- **Un panel de casa para la familia.** Una página en la red de tu casa, para móviles, tabletas y portátiles: qué hace ahora la mascota y su imagen en directo, los modos Compañía, Guardián y Privacidad, una rutina semanal, el día en casa, los juegos, la familia y sus interruptores, y los ajustes. Cada dispositivo se empareja una vez; quien es dueño lo ve todo, y el resto de la familia, lo suyo.
- **Para quien quiera trastear.** Una CLI y un servidor MCP permiten que tu propio asistente de IA use la cámara como cuerpo.

MyCamIsAlive se instala y se arranca desde la línea de comandos; después, el panel de casa cubre el uso diario. Algunas combinaciones más recientes solo cuentan por ahora con pruebas sin hardware o sondeos breves en el dispositivo. La [documentación](docs/) explica exactamente cómo se validó cada parte.

La observación del hogar se activa por separado con `--mind`. El panel de casa y los juegos solo se han probado por ahora con dispositivos simulados, todavía no con una cámara real.

## Tu privacidad

Las plantillas de caras, los recuerdos y el mapa de la casa se quedan en tu ordenador. Dar prioridad a lo local no significa funcionar sin conexión: los proveedores de voz y de IA que elijas reciben el audio, las imágenes y las instrucciones que necesitan para su trabajo. Las referencias biométricas desconocidas se comparan en local y se descartan, sin relacionar visitas. Las panorámicas (activas por defecto con `--mind chatgpt`) y los clips de sonido opcionales pueden incluir a otras personas; consulta la [guía del hogar](docs/home-guide.es.md).

## Pruébalo

**Qué necesitas**

- Una TP-Link Tapo C210 o C200, los modelos probados. Otras cámaras ONVIF motorizadas quizá puedan mirar y moverse, pero el soporte varía según el modelo. Hablar a través de la cámara solo funciona con cámaras Tapo.
- Una cuenta de cámara creada en la app Tapo (Camera Account, en los ajustes avanzados de la cámara). Algunos firmwares también requieren activar Third-Party Compatibility.
- Un ordenador o servidor doméstico en la red local de la cámara, con Python 3.11+, [uv](https://docs.astral.sh/uv/) y ffmpeg 5.1+. Se incluyen un Dockerfile y un `compose.yaml`.
- La contraseña de tu cuenta TP-Link, si quieres que MyCamIsAlive hable por la cámara.
- Para conversar, tu propia cuenta en uno de los proveedores de voz compatibles: ElevenLabs Agents, Gemini, OpenAI o xAI. El reconocimiento de voz también puede funcionar en local, con CPU o con una GPU NVIDIA.

Pagas directamente a tus proveedores. Mantenlo todo en tu red local: nunca expongas a internet las transmisiones de la cámara ni los servicios de MyCamIsAlive.

**Instalación**

La [guía de primeros pasos](docs/getting-started.md) explica la configuración y el uso de Docker. Para instalar la versión 0.1.0 desde GitHub:

```bash
uv tool install "mycamisalive @ https://github.com/jordicor/mycamisalive/archive/refs/tags/v0.1.0.zip"
mycamisalive setup          # guided: camera, language, persona and pet name
mycamisalive setup --hearing
mycamisalive secrets set GEMINI_API_KEY
mycamisalive doctor --live  # every check, with a fix for anything missing
mycamisalive go2rtc install
mycamisalive go2rtc start
mycamisalive models fetch face-yunet  # required for the default face-aware live mode
mycamisalive start --provider gemini
```

`setup` y `secrets set` piden contraseñas y claves sin mostrarlas. Nunca las pegues en un chat ni en el código.

Después, empareja tu móvil con el panel de casa: `mycamisalive panel pair --owner TU_NOMBRE` muestra un código QR y una dirección de la red de tu casa. La primera visita desde cada dispositivo avisa de que la conexión no es privada, porque el panel crea su propio certificado; continúa a la dirección indicada.

## Documentación

- [Primeros pasos](docs/getting-started.md): instalación, Docker, cámara y proveedores.
- [Guía del hogar](docs/home-guide.es.md) ([in English](docs/home-guide.md)): el manual completo para convivir con MyCamIsAlive.

MyCamIsAlive es un pequeño paquete de Python fijado a Opticnerve v0.3.0. [Opticnerve](https://github.com/jordicor/opticnerve) es el motor abierto que conecta los ojos de una cámara con cerebros de IA. [Jibwing](https://github.com/jordicor/jibwing-ai-cameraman-for-solo-creators) usa el mismo motor como compañero de rodaje. Un producto es un enfoque, no un muro de pago: todas las capacidades del hogar siguen disponibles en cualquier cámara compatible.

## Licencia y contribuciones

MIT. Los modelos y las dependencias de terceros pueden tener sus propias licencias, enlazadas desde la documentación técnica. MyCamIsAlive es un proyecto independiente, sin relación con TP-Link.

Los errores, las ideas y las historias de hogares reales son bienvenidos en [issues](https://github.com/jordicor/mycamisalive/issues), igual que los pull requests.

## Quién está detrás

**Un laboratorio de OjoCentauri.** OjoCentauri es la división de IA de Acerting Art Inc., con sede en Florida. MyCamIsAlive es obra de [Jordi Cor](https://jordicor.com), el creador que hay detrás de Acerting Art. Además, fue consultor YouTube Certified y trabajó con más de 30 canales, entre ellos el del FC Barcelona. MyCamIsAlive y Jibwing nacen de una misma idea: una sola mente de IA que puede vivir en muchos cuerpos de cámara.

Sigue el desarrollo y la primera demo real: [YouTube](https://youtube.com/@JordiCor) · [LinkedIn](https://www.linkedin.com/in/jordicor/) · [X](https://x.com/jordicor)

Más del laboratorio: [GranSabio](https://gransabio.jordicor.com), además de Aurvek, Axiotheon, KatariShoji y Atagia en [jordicor.com](https://jordicor.com).
