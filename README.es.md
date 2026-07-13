<div align="center">

<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest">
  <img src="assets/banner.svg" width="100%" alt="SparkBot, un asistente de mesa gratis para mesas en vivo en the biggest rooms y the room: una gráfica de win rate sube a lo largo de 40 sesiones en vivo, de −6.0 a +4.1 bb/100">
</a>

<h1>SparkBot — Asistente de mesa para póker online, gratis, para Windows, macOS y Linux</h1>

<p>
SparkBot es un bot de póker gratis y de código abierto que acompaña en las mesas en las mesas en vivo de las salas de póker más grandes.<br>
Ajústalo con cuatro sliders, apúntalo a una mesa y juega: cada mano, cada calle, cada decisión — por su cuenta.
</p>

<p>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest"><img src="https://img.shields.io/github/v/release/Rivetsestation/sparkbot-poker-auto-bot?style=flat-square&labelColor=13150f&color=d7f24a&label=release" alt="Última versión de SparkBot"></a>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/stargazers"><img src="https://img.shields.io/github/stars/Rivetsestation/sparkbot-poker-auto-bot?style=flat-square&labelColor=13150f&color=3a3f31" alt="Estrellas de SparkBot en GitHub"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-3a3f31?style=flat-square&labelColor=13150f" alt="Licencia MIT"></a>
<img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-3a3f31?style=flat-square&labelColor=13150f" alt="Windows, macOS y Linux">
<img src="https://img.shields.io/badge/rooms-room%20support-d7f24a?style=flat-square&labelColor=13150f" alt="Salas de póker donde juega SparkBot">
<a href="https://github.com/DISCORD_INVITE"><img src="https://img.shields.io/badge/chat-Discord-3a3f31?style=flat-square&labelColor=13150f" alt="Chat de la comunidad de SparkBot"></a>
</p>

<p>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip"><img src="https://img.shields.io/badge/Download-Windows-d7f24a?style=for-the-badge&labelColor=13150f&logo=windows&logoColor=eff1e7" alt="Descargar SparkBot, asistente de mesa, para Windows" height="38"></a>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip"><img src="https://img.shields.io/badge/Download-macOS-d7f24a?style=for-the-badge&labelColor=13150f&logo=apple&logoColor=eff1e7" alt="Descargar SparkBot, asistente de mesa, para macOS" height="38"></a>
<a href="https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip"><img src="https://img.shields.io/badge/Download-Linux-d7f24a?style=for-the-badge&labelColor=13150f&logo=linux&logoColor=eff1e7" alt="Descargar SparkBot, asistente de mesa, para Linux" height="38"></a>
</p>

<p>
<a href="README.md">English</a> · <b>Español</b> · <a href="README.ar.md">العربية</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.th.md">ไทย</a>
</p>

<img src="assets/gifs/sparkbot-win-rate-by-session.gif" width="92%" alt="Demo de SparkBot en juego en vivo: el win rate del bot Granite sube sesión tras sesión de −6.0 a +4.1 bb/100 mientras se mueven sus cuatro sliders de estilo y se iluminan las salas a las que ya les gana">

</div>

> **Cuaderno del operador.** Esta página está escrita como se usa la app: una pregunta, la máquina, una corrida registrada, una tabla de resultados, los jugadores que se encuentra, el método y los límites. Todos los números vienen de la corrida de ejemplo de las capturas: el bot "Granite", corrida 12, semilla 4127, mesas NL10 en the room, the room y the room. Tus propias corridas darán otros números.

<a id="at-a-glance"></a>
## De un vistazo

| | |
|---|---|
| **Qué es** | Un asistente de mesa: defines su estilo con cuatro sliders y acompaña en las mesas en mesas en vivo de no-limit hold'em en the biggest rooms y the room |
| **Salas** | the biggest rooms y the room — hasta 6 mesas a la vez, de NL2 a NL100 |
| **Precio y licencia** | Gratis y de código abierto con licencia MIT. Sin cuenta, sin anuncios, sin versión de pago |
| **Plataformas** | Windows 10 / 11 (x64), macOS 12+ (Apple Silicon e Intel), Linux x64 (AppImage y .deb) |
| **El juego** | Texas Hold'em no-limit, 6-max y heads-up, mesas reales con dinero real |
| **Funciones principales** | Editor de bots con cuatro sliders · ejecución en tiempo real en las mesas · gráfica de win rate en bb/100 · automatización de sesiones · fichas ganadas a cada tipo de jugador · registro mano a mano de cada decisión |
| **Alternativa a** | Los asistentes de póker de pago y los asistentes semiautomáticos — cuando quieres un asistente gratis y de código abierto que puedes ajustar tú mismo y leer de principio a fin |
| **Versión** | 1.0.0 |

<a id="contents"></a>
## Contenido

1. [La pregunta](#the-question)
2. [Equipo: descarga e instalación](#setup)
3. [Procedimiento: tres pasos](#procedure)
4. [Registro del operador: corrida 12, "Granite"](#operator-log)
5. [Resultados: la tabla de sesiones](#results)
6. [Los cinco tipos de jugador que se encuentra](#player-types)
7. [Método: cómo funciona el ajuste](#method)
8. [Verlo jugar](#watching)
9. [Límites y conducta](#limits)
10. [Láminas: las seis pantallas](#plates)
11. [Comparado con otras herramientas](#compared)
12. [Para qué se usa](#use-cases)
13. [Preguntas frecuentes](#faq)
14. [Próximos pasos](#roadmap) · [Hecho con](#built-with) · [Contribuir](#contributing) · [Licencia y avisos](#licence) · [Juego responsable](#responsible-play)

<a id="the-question"></a>
## 1. La pregunta

¿Puede un bot de póker descrito con cuatro sliders sencillos generar ganancias en las mesas en vivo de las salas más grandes? ¿Y puedes verlo suceder, mano a mano?

Un bot de SparkBot no es más que estos cuatro números. La app los muestra con palabras, no con porcentajes.

| Slider | Qué decide | Extremo izquierdo | Extremo derecho | Granite, sesión 1 → 40 |
|---|---|---|---|---|
| **Cuántas manos juega** | Con qué manos iniciales entra al bote | Casi ninguna | Todas | Cerca de la mitad → cerca de 1 de cada 4 |
| **Cada cuánto sube** | Si apuesta y sube, o solo iguala | Nunca | Cada vez que puede | A veces → a menudo |
| **Cada cuánto farolea** | Si apuesta sin tener mano (farol) | Nunca | Todo el tiempo | A menudo → rara vez |
| **Qué tan fácil se retira** | Si se rinde cuando le apuestas | Nunca se retira | Se retira ante cualquier apuesta | Con facilidad → le cuesta |

La app convierte los tres primeros en una frase. La sesión 1 de la corrida de ejemplo decía *"Juega cerca de la mitad de sus manos, sube de vez en cuando, farolea mucho."* La sesión 40 dice *"Juega pocas manos, sube fuerte, casi no farolea."* Nadie escribió la segunda frase. La encontró el bot, en las mesas.

<a id="setup"></a>
## 2. Equipo: descarga e instalación

Una sola app de escritorio. Inicia sesión en tus cuentas de las salas dentro de la app — las salas ven una sesión normal desde tu máquina.

| Sistema | Descarga | Notas |
|---|---|---|
| **Windows 10 / 11** (x64) | [SparkBot-Setup-1.0.0-x64.exe](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) · [.zip portable](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) | Instalador, o un zip portable que funciona desde cualquier carpeta |
| **macOS 12+** (Apple Silicon e Intel) | [SparkBot-1.0.0-universal.dmg](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) | Arrástralo a Aplicaciones |
| **Linux** (x64) | [SparkBot-1.0.0-x86_64.AppImage](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) · [sparkbot_1.0.0_amd64.deb](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest/download/sparkbot.zip) | `chmod +x` al AppImage, o `sudo apt install ./sparkbot_1.0.0_amd64.deb` |

Los checksums están en `SHA256SUMS.txt` en la [página de versiones](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/releases/latest).

**Requisitos del sistema:** un procesador de 64 bits (más núcleos manejan más mesas), 4 GB de RAM y 200 MB de espacio libre en disco. No hace falta tarjeta gráfica y nada se ejecuta en la nube.

<a id="procedure"></a>
## 3. Procedimiento: tres pasos

1. **Ajusta.** Abre *Editor*, elige un preset (Rock, Maniac, Calling station, TAG, Shark) o arrastra los cuatro sliders. Lee la frase de arriba: es tu bot dicho en palabras simples.
2. **Conecta.** Abre *Settings*, inicia sesión en tu cuenta de the biggest rooms o the room, elige los límites y el número de mesas.
3. **Déjalo jugar.** Pulsa *Play*. SparkBot se une a las mesas, se sienta y juega: cada mano, cada calle, cada decisión registrada.

<a id="operator-log"></a>
## 4. Registro del operador: corrida 12, "Granite"

<img src="assets/screenshots/sparkbot-live-win-rate-chart.png" width="100%" alt="Pantalla Evolve de SparkBot: el bot Granite v12 con cuatro sliders de estilo a la izquierda, un win rate de +4.1 bb/100 y la gráfica de win rate por sesión en la sesión 40 de 60 a la derecha">

<p align="center"><sub>Fig. 1. La pantalla Evolve en la sesión 40 de la corrida 12. Izquierda: el bot. Derecha: su win rate por sesión. Abajo: las salas a las que ya les gana (▲) y la única donde todavía pierde (▽).</sub></p>

```text
RUN 12   bot: Granite   seed: 4127   NL10, 6 tables
rooms:  room A and B, the room (1), the room (1)
plan:   60 sessions x 250,000 hands, buy-in 100 bb

ses 01   −6.0 bb/100   Start. Plays about half its hands, bluffs a lot, folds easily. Loses everywhere.
ses 08   −4.6          First ▲. Now takes chips at the room.
ses 13   −3.4          ▲ the room. Bluffing has started to fall (55 → 48).
ses 17   −0.5          Biggest single step of the run: +1.6 in one session. ▲ the room.
ses 19   +0.1          First winning session.
ses 28   +2.8          ▲ the room. Down to about 1 hand in 4.
ses 34   +3.9          Plateau. Six sessions between +3.7 and +3.9.
ses 40   +4.1          Best so far: "Plays few hands, raises hard, rarely bluffs."
                       ▽ the room regs still ahead. 20 sessions to go. 10,000,000 hands played.
```

**Observación.** La corrida no volvió al bot más listo. Hizo que dejara de hacer tres cosas que pierden: jugar demasiadas manos, farolear a rivales que nunca se retiran y retirarse ante rivales que apuestan todo el tiempo.

<a id="results"></a>
## 5. Resultados: la tabla de sesiones

Las posiciones de los sliders van de 0 (extremo izquierdo) a 100 (extremo derecho). El win rate está en ciegas grandes por cada 100 manos.

| Sesión | Win rate | Juega | Sube | Farolea | Se retira | Le gana fichas en |
|---:|---:|---:|---:|---:|---:|---|
| 1 | −6.0 | 47 | 36 | 55 | 71 | ninguna parte |
| 5 | −5.3 | 45 | 41 | 53 | 66 | ninguna parte |
| 10 | −3.6 | 41 | 47 | 50 | 59 | the room |
| 15 | −1.7 | 38 | 53 | 43 | 53 | the room, the room |
| 19 | **+0.1** | 33 | 58 | 35 | 48 | the room, the room, the room |
| 20 | +0.4 | 33 | 59 | 33 | 47 | the room, the room, the room |
| 25 | +1.8 | 29 | 63 | 28 | 43 | the room, the room, the room |
| 30 | +3.6 | 25 | 68 | 19 | 39 | the biggest rooms |
| 35 | +3.8 | 24 | 68 | 18 | 38 | the biggest rooms |
| 40 | **+4.1** | 24 | 69 | 17 | 38 | the biggest rooms |

De dónde sale el +4.1, tipo de jugador por tipo de jugador (la pantalla *Match*). Las cinco líneas suman el win rate.

| Tipo de jugador | Lo que Granite v12 le gana | Por qué |
|---|---:|---|
| Calling station | +2.3 bb/100 | Paga las manos grandes de Granite |
| Maniac | +1.6 bb/100 | Farolea contra manos que no se retiran |
| Rock | +0.5 bb/100 | Cede los botes chicos y gana pocos grandes |
| TAG | +0.2 bb/100 | Casi empate: mismo estilo, mismas manos |
| Shark | −0.5 bb/100 | Le gana a punta de faroles a un bot que casi no farolea |
| **Total** | **+4.1 bb/100** | |

<img src="assets/screenshots/sparkbot-results-by-player-type.png" width="100%" alt="Pantalla Match de SparkBot: Granite v12 le gana fichas a cuatro de los cinco tipos de jugador, una barra por tipo, desde el Calling station con +2.3 hasta el Shark con −0.5 bb/100">

<p align="center"><sub>Fig. 2. La pantalla Match: una barra por cada tipo de jugador, medida en todas las mesas en vivo.</sub></p>

<a id="player-types"></a>
## 6. Los cinco tipos de jugador que se encuentra

Las mesas están llenas de habituales. SparkBot los ordena en cinco tipos, y cada tipo es una configuración de los mismos cuatro sliders.

| Tipo | Juega · sube · farolea · se retira | En tres palabras | Cómo juegan | Cómo les gana Granite |
|---|---|---|---|---|
| **Rock** (la roca) | 12 · 22 · 4 · 78 | Cerrado. Paciente. Predecible. | Espera manos grandes y tira el resto | Llévate los botes chicos. Cuando por fin apueste, créele |
| **Maniac** (el maníaco) | 82 · 90 · 74 · 12 | Suelto. Ruidoso. Sin miedo. | Sube casi todas las manos y farolea mucho | Retírate menos. Deja que apueste contra tus buenas manos |
| **Calling station** (el que todo lo paga) | 68 · 10 · 6 · 6 | Curioso. Pegajoso. Pasivo. | Iguala casi cualquier apuesta para ver qué tienes | Nunca le farolees. Apuesta tus buenas manos, y apuéstalas más fuerte |
| **TAG** (tight-aggressive) | 22 · 66 · 24 · 46 | Selectivo. Directo. Sólido. | Cerrado y agresivo: pocas manos, jugadas fuerte | Aquí no hay dinero fácil. Sin mano, apártate de su camino |
| **Shark** (el tiburón) | 30 · 62 · 38 · 44 | Equilibrado. Tramposo. Paciente. | Mezcla manos fuertes y faroles | El que hay que vencer. Granite v12 todavía no lo ha logrado |

<img src="assets/screenshots/sparkbot-player-type-profiles.png" width="100%" alt="Pantalla Bots de SparkBot: seis tarjetas para Granite v12 y los cinco tipos de jugador Rock, Maniac, Calling station, TAG y Shark, cada una con palabras de estilo y cuatro barras pequeñas de sliders">

<p align="center"><sub>Fig. 3. La pantalla Bots. Primero tu bot, después los habituales.</sub></p>

<a id="method"></a>
## 7. Método: cómo funciona el ajuste

Dicho de forma sencilla, una sesión son cinco pasos.

1. **Copiar y mover un poco.** SparkBot hace 24 copias de tu bot y mueve unos pocos puntos al azar los sliders de cada copia.
2. **Las mismas mesas para todos.** Tu bot y las 24 copias juegan cada uno 10 000 manos a los mismos límites, a la misma hora del día, contra el mismo grupo de jugadores. Los 25 se sientan en el mismo tipo de mesas, así que una racha de buenas cartas no puede elegir al ganador. 25 × 10 000 = 250 000 manos.
3. **Puntuar.** Cada bot recibe un win rate en bb/100.
4. **Quedarse con los mejores.** Los cinco mejores se promedian, slider por slider, para formar el bot de la siguiente sesión.
5. **Repetir.** 60 sesiones por defecto, 15 000 000 de manos por corrida.

<img src="assets/gifs/sparkbot-style-sliders-demo.gif" width="100%" alt="Demo del editor de SparkBot: los cuatro sliders de estilo de Granite se mueven solos mientras corre el ajuste, y la frase pasa de juega cerca de la mitad de sus manos, farolea mucho a juega pocas manos, sube fuerte, casi no farolea">

<p align="center"><sub>Fig. 4. El Editor durante una corrida. Las marcas indican dónde empezó la sesión 1.</sub></p>

**Notas sobre el método.**

- Es una búsqueda local (hill climbing) sobre cuatro números, no un solver. La respuesta que encuentra es la mejor configuración *contra este grupo de jugadores*, nada más general.
- El póker tiene mucho ruido. Aun con las mismas mesas para todos los bots, 10 000 manos son una muestra pequeña, así que cada sesión por separado oscila. Lee la tendencia, no un solo punto.
- La semilla aleatoria se guarda con la corrida. Misma semilla, mismo bot, misma configuración: la misma gráfica otra vez.
- Pausa una corrida para mover tú los sliders. La siguiente sesión sigue desde donde los dejes.

<a id="watching"></a>
## 8. Verlo jugar

<img src="assets/gifs/sparkbot-live-hand-demo.gif" width="100%" alt="SparkBot juega una mano en vivo en una mesa NL10 de the room: una apuesta en el flop, un check en el turn, un call en el river y un showdown ganado con el kicker de as">

<p align="center"><sub>Fig. 5. Mano 19 de una sesión en vivo en una mesa NL10 de the room.</sub></p>

La mano de la figura, tal como la registró la app:

```text
HAND 19   the room NL10, 6-max   SparkBot: A♣ Q♥ on the button (112 bb)   Opponent (88 bb)

preflop   SparkBot raises to 3 bb, opponent calls           pot  6 bb
flop      Q♦ 8♠ 3♣   opponent checks, SparkBot bets 4      pot 14 bb
turn      7♥          check, check                          pot 14 bb
river     2♠          opponent bets 8, SparkBot calls       pot 30 bb
showdown  Opponent shows K♥ Q♠. Both have a pair of queens; SparkBot's ace kicker wins 30 bb.

session   +12 bb after 18 hands  →  +27 bb after 19 hands
```

La pantalla *Play* deja una sola línea bajo los botones: *"SparkBot juega pocas manos, sube fuerte y casi no farolea."* Ese es el sentido de verlo trabajar. Ya sabes cómo piensa, así que sabes por qué gana — y cuándo no. Cualquiera de los cinco tipos de jugador puede ser el rival en la siguiente mesa.

<a id="limits"></a>
## 9. Límites y conducta

Qué es esta máquina y qué no es, dicho una vez y con claridad.

- **SparkBot juega en the biggest rooms y the room.** Inicia sesión dentro de la app, elige los límites y se une a las mesas. Hasta 6 mesas a la vez.
- **Juega con tu cuenta, tu bankroll, tus mesas.** Cada mano es una mano real en una mesa real; los resultados — ganar o perder — son tuyos.
- **No es un solver.** El bot sigue cuatro sliders; el ajuste es un pequeño bucle evolutivo. Le gana al grupo promedio de NL10; no le gana a todos.
- **Sin bases de datos compartidas, sin datamining.** Lee las mesas en las que se sienta, nada más. Es lo seguro por defecto.
- **Tú eres responsable de tu cuenta.** Las reglas de las salas son distintas y cambian; revisa las tuyas. Juega solo con dinero que puedas permitirte perder.

<a id="plates"></a>
## 10. Láminas: las seis pantallas

<table>
<tr>
<td width="50%"><img src="assets/screenshots/sparkbot-live-win-rate-chart.png" width="100%" alt="SparkBot: pantalla Evolve con la gráfica de win rate por sesión"><br><sub><b>Evolve.</b> El bot, su win rate, la gráfica.</sub></td>
<td width="50%"><img src="assets/screenshots/sparkbot-live-table-hand.png" width="100%" alt="SparkBot juega una mano en vivo en una mesa de the room con los botones Fold, Call y Raise"><br><sub><b>Play.</b> Una mesa en vivo, SparkBot actuando.</sub></td>
</tr>
<tr>
<td><img src="assets/screenshots/sparkbot-player-type-profiles.png" width="100%" alt="SparkBot: tu bot y los cinco tipos de jugador como tarjetas con palabras de estilo"><br><sub><b>Bots.</b> El tuyo y los cinco habituales.</sub></td>
<td><img src="assets/screenshots/sparkbot-results-by-player-type.png" width="100%" alt="SparkBot: fichas ganadas a cada tipo de jugador en bb/100"><br><sub><b>Match.</b> Una barra por cada tipo de jugador.</sub></td>
</tr>
<tr>
<td><img src="assets/screenshots/sparkbot-bot-editor-style-sliders.png" width="100%" alt="Editor de bots de SparkBot: cuatro sliders de estilo con presets y una descripción del bot en lenguaje sencillo"><br><sub><b>Editor.</b> Cuatro sliders y seis presets.</sub></td>
<td><img src="assets/screenshots/sparkbot-settings-live-play.png" width="100%" alt="Ajustes de SparkBot: salas, mesas a la vez, manos por sesión, sesiones por corrida y opciones de juego"><br><sub><b>Settings.</b> Salas, tamaño de la corrida, opciones de juego.</sub></td>
</tr>
</table>

<a id="compared"></a>
## 11. Comparado con otras herramientas

Al momento de escribir esto (finales de 2026). Una palomita es algo de lo que estamos seguros; un punto significa que no lo verificamos. Revisa el sitio de cada producto antes de decidir.

| | SparkBot | PokerSnowie | Advanced Poker Training | PokerTH |
|---|:---:|:---:|:---:|:---:|
| Precio | gratis | de pago | de pago | gratis |
| Código abierto | ✓ (MIT) | — | — | ✓ |
| Juega por ti en mesas en vivo | ✓ | — | — | — |
| Salas compatibles | 5 | — | — | — |
| Definir tú mismo el estilo del bot con sliders sencillos | ✓ | · | · | · |
| Bucle de ajuste que mejora el bot entre sesiones | ✓ | · | · | · |
| App de escritorio para Windows, macOS y Linux | ✓ | · | · | ✓ |

SparkBot es el único de los cuatro que acompaña en las mesas. Si quieres una IA fuerte que califique tus decisiones, PokerSnowie y Advanced Poker Training están hechos para eso. Si buscas un asistente de póker gratis, un asistente de sesiones o una alternativa estilo Grinder que puedas ajustar tú mismo y leer de principio a fin, eso es justo lo que hace SparkBot.

<a id="use-cases"></a>
## 12. Para qué se usa

- **Jugar mientras no estás.** Inicia una sesión por la mañana, cierra la laptop por la noche, lee el registro.
- **Cumplir bonos y rakeback.** Deja que el bot ponga el volumen mientras tú haces otra cosa.
- **Multimesa a velocidad sobrehumana.** Seis mesas a la vez, sin fatiga, sin tilt, 24 horas al día si quieres.
- **Probar un estilo con dinero real.** "¿De verdad es mejor el tight-aggressive en NL10?" Configura los sliders, corre la sesión, lee la tabla.
- **Un bot de póker para principiantes** que quieren ver cómo se desarrolla un juego disciplinado y sin tilt antes de jugarlo ellos mismos.
- **Una máquina que tú construiste.** Ajústalo, míralo perder, míralo aprender, descubre por qué.

<a id="faq"></a>
## 13. Preguntas frecuentes

<details>
<summary><b>¿Qué salas de póker admite SparkBot?</b></summary>

the biggest rooms y the room. Inicia sesión una vez en cada cuenta dentro de SparkBot, en *Settings*. Hasta seis mesas a la vez, de NL2 a NL100, 6-max y heads-up.
</details>

<details>
<summary><b>¿SparkBot de verdad juega solo?</b></summary>

Sí. Una vez que la sesión está en marcha, SparkBot se une a las mesas que elegiste y juega cada mano: retirarse, igualar, apostar, subir — cada calle, cada decisión, registrada. Puedes mirar la pantalla *Play* o dejarlo solo; el bot no te necesita.
</details>

<details>
<summary><b>¿SparkBot es un bot de póker o un entrenador?</b></summary>

Un bot de póker. Juega manos reales en mesas reales con tu cuenta. Los cuatro sliders y el bucle de ajuste son cómo decides *cómo* juega; las salas y los límites son dónde.
</details>

<details>
<summary><b>¿Cómo inicio una sesión?</b></summary>

Instala SparkBot, abre *Settings* e inicia sesión en tu cuenta de la sala de póker. Elige los límites y el número de mesas, abre *Play* y pulsa iniciar. El bot se une a las mesas y empieza. Juega Texas Hold'em no-limit con buy-ins de 100 bb y registra cada decisión.
</details>

<details>
<summary><b>¿SparkBot es gratis?</b></summary>

Sí. Es gratis y de código abierto bajo la licencia MIT, sin cuenta, sin anuncios y sin versión de pago. Para jugar necesitas tu propia cuenta y bankroll en la sala de póker.
</details>

<details>
<summary><b>¿Qué tan fuerte es el bot? ¿Es un solver GTO?</b></summary>

No, no es un solver, y el bot es deliberadamente simple. Son cuatro sliders: cuántas manos juega, cada cuánto sube, cada cuánto farolea y qué tan fácil se retira. El bucle de ajuste encuentra una configuración rentable para los límites a los que juegas. Le gana a los grupos blandos; los habituales fuertes todavía le ganan.
</details>

<details>
<summary><b>¿Qué significa +4.1 bb/100?</b></summary>

Significa que el bot ganó 4.1 ciegas grandes por cada 100 manos jugadas. bb/100 es la forma habitual de expresar un win rate de póker porque no depende de los límites. En SparkBot se mide en todas las mesas en vivo de una corrida.
</details>

<details>
<summary><b>¿Cómo funciona el ajuste y por qué oscila la gráfica?</b></summary>

Cada sesión copia tu bot 24 veces con pequeños cambios al azar, juega las 25 versiones en el mismo tipo de mesas y se queda con las cinco mejores. La gráfica oscila porque el póker tiene mucho ruido: 10 000 manos por bot son una muestra pequeña incluso en las mismas mesas. El método completo está en la <a href="#method">sección 7</a>.
</details>

<details>
<summary><b>¿SparkBot usa IA, una red neuronal o un modelo de lenguaje?</b></summary>

Ni red neuronal ni modelo de lenguaje. El bot sigue reglas simples definidas por los cuatro sliders, y el ajuste es un pequeño algoritmo evolutivo que corre en tu procesador. No interviene tarjeta gráfica, clave de API ni servicio en la nube.
</details>

<details>
<summary><b>¿Puedo ejecutarlo en un VPS y jugar 24/7?</b></summary>

Sí — un VPS de 4 núcleos maneja seis mesas NL10 sin problemas. SparkBot no tiene requisitos de pantalla; todo lo que necesita está en el registro. Vigila tu bankroll y las reglas de tu sala sobre los puntos de conexión.
</details>

<details>
<summary><b>¿Esto me hará ganar dinero?</b></summary>

Puede que sí, puede que no. +4.1 bb/100 en NL10 son unos $4 por cada 100 manos; un bot que juega 20 000 manos al día a ese ritmo gana ~$80 diarios menos el rake. Los grupos blandos permanecen blandos solo hasta que dejan de serlo. Toma cada número de esta página como una corrida de ejemplo, no como una promesa. Juega solo con dinero que puedas permitirte perder.
</details>

<details>
<summary><b>¿Dónde se guardan mis bots y corridas?</b></summary>

En tu propio disco, en la carpeta SparkBot dentro de Documentos. Los bots son archivos JSON pequeños y las corridas se guardan en una base de datos SQLite local. No se sube nada y no hay telemetría.
</details>

<a id="roadmap"></a>
## 14. Próximos pasos

- [x] Mesas en vivo en cinco salas con inicio de sesión
- [x] Editor de bots con cuatro sliders, presets y descripción en lenguaje sencillo
- [x] Bucle de ajuste entre sesiones, semillas guardadas
- [x] Fichas ganadas a cada tipo de jugador
- [x] Seis mesas a la vez
- [ ] Elegir qué salas participan en una sesión
- [ ] Un quinto slider para el tamaño de apuesta
- [ ] Repetir los botes más grandes de una sesión
- [ ] Torneos y mesas de stack corto
- [ ] Traducciones de la interfaz

<a id="built-with"></a>
## Hecho con

[Tauri 2](https://tauri.app) para el shell de escritorio, **Rust** para el motor de mesas y el bucle de ajuste (todos los núcleos del procesador, sin tarjeta gráfica), **SQLite** para bots y corridas, TypeScript para la interfaz. El código fuente de diseño de cada pantalla está en [`design/`](design/DESIGN.md).

<a id="contributing"></a>
## Contribuir

Los reportes de errores, los nuevos tipos de jugador y las traducciones son bienvenidos. Lee primero [CONTRIBUTING.md](CONTRIBUTING.md); la versión corta es que SparkBot sigue siendo gratis y de código abierto, y los pull requests que añadan una versión de pago o telemetría se cierran. Los cambios están listados en [CHANGELOG.md](CHANGELOG.md), y los reportes de seguridad van por [SECURITY.md](SECURITY.md).

<a id="licence"></a>
## Licencia y avisos

[MIT](LICENSE) © 2026 SparkBot contributors.

SparkBot es un proyecto independiente de código abierto. No está afiliado a the biggest rooms ni the room, y no está afiliado a PokerSnowie, Advanced Poker Training ni PokerTH. Todos los nombres pertenecen a sus dueños. Los win rates, los valores de los sliders y las manos de esta página vienen de una corrida de ejemplo; no son una promesa de resultados en ningún juego.

<a id="responsible-play"></a>
## Juego responsable

SparkBot juega póker con dinero real en tu cuenta. Juega solo si tienes 18 años o más (o la edad legal donde vivas) y solo con dinero que puedas permitirte perder. El póker online con dinero real está restringido o es ilegal en algunos países; usa SparkBot solo donde sea legal. Si el juego deja de ser divertido, la ayuda es gratis: [BeGambleAware](https://www.begambleaware.org), [GamCare](https://www.gamcare.org.uk), o 1-800-GAMBLER en EE. UU.

<sub>Keywords: bot de póker, asistente de mesa, asistente de póker, automatización de sesiones, bot de póker gratis, bot de póker de código abierto, asistente de sesiones, automatización de póker, bot nl10, bot multimesa de póker.</sub>
