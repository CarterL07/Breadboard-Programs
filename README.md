
# Breadboard Programs

Embedded systems and microcontroller prototyping projects built with **Arduino Nano (C/C++)** and **Raspberry Pi Pico (MicroPython)**.

## Projects

* **Weather Button Swap (`WeatherButtonSwapPico/`)** — Drives a 240×320 ILI9341 color TFT display over **40 MHz SPI** using MicroPython. Renders animated RGB565 pixel-art weather states (Sun, Rain, Snow) cycled via an **interrupt-driven (`IRQ`)** pushbutton with 200 ms debouncing and a non-blocking animation loop.
  * *Hardware:* Raspberry Pi Pico, ILI9341 TFT Display (`GP17–GP21`), Pushbutton (`GP15`)
* **Reaction Time Game (`reactiontimegame.ino`)** — Measures user reflex speed with **millisecond precision (`millis()`)** using randomized 2–5 s delays seeded by analog noise (`A0`), early-press ("cheating") detection, piezo buzzer audio cues, and 9600-baud Serial output.
  * *Hardware:* Arduino Nano, Pushbutton (`D2`), LED (`D3`), Piezo Buzzer (`D4`)
* **LED Dice Roller (`diceroller.ino`)** — Controls 7 LEDs in a physical die layout using a 2D `byte` lookup table (`dicePatterns[6][7]`). Features 20 ms software debouncing, press-and-release gating, and a decelerating roll animation.
  * *Hardware:* Arduino Nano, 7 LEDs (`D2–D8`), Pushbutton (`D9`)

## Structure
```text
breadboard-programs/
├── WeatherButtonSwapPico/   # Main.py & ili9341.py driver
├── diceroller.ino
└── reactiontimegame.ino
