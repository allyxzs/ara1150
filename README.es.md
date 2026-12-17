# ARA 1150 · Compañero de Mayores

[English](README.md) · [Português](README.pt-BR.md) · **Español**

![Demostración de ARA 1150](assets/demo.gif)

![Logo de ARA 1150](assets/logo.svg)

> Una casa acogedora para el día: rutinas, recordatorios genéricos
> amables y tiempo para la gente — en letras grandes y amigables.
> Local, privado, trilingüe (EN/PT/ES).

Familia **11xx · Personas, Cuidado y Bienestar**. Solo biblioteca
estándar de Python 3, cero dependencias, servidor solo en
`127.0.0.1:11500`. Nada sale de tu máquina: sin nube, sin CDN, sin
telemetría, sin cuenta.

## Qué hace

Describes la rutina diaria de una persona mayor — horarios de despertar
y dormir más momentos con hora (comidas, higiene, actividad suave,
tiempo social, descanso, citas y recordatorios de medicación
**genéricos**) — y construye:

- una **línea de tiempo** amigable para un día de la semana, en texto grande;
- los **próximos recordatorios** desde una hora de referencia
  ("en 30 minutos");
- la **cobertura** del día de un vistazo (cuántas comidas, momentos
  sociales, actividades…);
- **sugerencias** amables (menos de 3 comidas, sin tiempo social, sin
  descanso…);
- chequeos de **intervalos largos** (4h+ sin nada planificado
  despierto) y de **apretamiento** (momentos a menos de 15 minutos).

La página web es una **casa acogedora** ámbar y verde oscuro, con
ventanas encendidas, una tarjeta grande de "a continuación", casillas
de "hecho" guardadas en el navegador y un formulario para añadir un
recordatorio amable al día. Interfaz completa en inglés (por defecto),
portugués y español, con selector visible y preferencia guardada.

**Solo recordatorios genéricos, a propósito:** campos como `dose`,
`dosage` o `prescription` se rechazan al instante. Un recordatorio
puede decir "recordatorio de la medicación de la noche (según lo
recetado)" — qué tomar y cuánto lo decide solo el profesional que lo
recetó, nunca esta herramienta.

## Demostración (determinista, sin conexión, ficticia)

`./bin/ara1150 demo` usa una rutina ficticia (Dona Lúcia, despierta de
07:00 a 22:00, 12 momentos) con fecha de referencia 2026-12-17. Salida
real (resumida):

```text
ARA 1150 · Elder Companion — demo day (2026-12-17, fictional)
Dona Lúcia (fictional) · mon · awake 07:00–22:00 (15.0h) · 12 routine items
  ✓ 07:00  [wake] Wake up, open the curtains
  ✓ 07:30  [meal] Breakfast and morning medication reminder (as prescribed)
  · 09:30  [activity] Gentle walk in the garden, as tolerated
  ...
Next up: 09:30 Gentle walk in the garden, as tolerated (in 30 min)
```

`./bin/ara1150 demo --lang es` (o `pt`) muestra el título en
español/portugués; `--json` entrega el análisis completo en JSON.

![Captura de ARA 1150](assets/print.png)

![Gráfico de ARA 1150](assets/grafico.svg)

El gráfico (`assets/grafico.svg`) lo genera el propio código
(`./bin/ara1150 grafico`) y es determinista byte a byte.

## Cómo ejecutarlo

```sh
./bin/ara1150 demo                        # demostración sin conexión
./bin/ara1150 demo --lang es              # título de la demo en español
./bin/ara1150 plan exemplo/rotina.json    # analizar tu JSON de rutina
./bin/ara1150 grafico assets/grafico.svg
./bin/ara1150 serve                       # http://127.0.0.1:11500/
./bin/ara1150 --version
make check                                # pruebas + diff del gráfico + demo + ejemplo
```

JSON de entrada: `{name?, wake, sleep, items: [{time "HH:MM", title,
category, days?}]}` con categorías `wake, meal, hygiene, activity,
social, rest, appointment, medication_reminder, other` — ver
`exemplo/rotina.json`.

## API local

| Ruta | Qué |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1150","porta":11500}` |
| `GET /api/demo` | el análisis de demostración determinista en JSON |
| `POST /api/plan` | JSON de la rutina (opcionalmente `{routine, day, now}`) → análisis en JSON (400 si es inválido, incluidos campos de dosis) |

## Pruebas

`python3 -m unittest discover -s tests -v` — día de demostración,
sugerencias/intervalos/apretamiento, rechazo de campos de dosis,
validación, filtro por día de semana, paridad de claves trilingües,
i18n incrustado + selector + inglés por defecto, los 3 README
enlazándose, endpoints HTTP y el archivo de ejemplo. CI en ubuntu-24.04.

## Privacidad

Local y privado por diseño: escucha solo en `127.0.0.1:11500`, solo
biblioteca estándar, ninguna petición externa. Las rutinas se quedan
en tu máquina.

## Límites honestos

Esto organiza **solo rutinas y recordatorios genéricos**. No define
dosis, horarios de medicación ni recetas, no vigila la salud, no
detecta caídas ni emergencias, no llama a nadie, y **nunca sustituye a
la familia, los cuidadores o los profesionales de salud**. Las
sugerencias de actividad son genéricas ("según se tolere") — lo que es
seguro para una persona concreta es decisión suya y de sus
profesionales de salud.

## Licencia

MIT © 2026 allyxzs — ver [LICENSE](LICENSE).
