from machine import Pin, SPI
import time
from ili9341 import Display, color565

# --- 1. Initialize Display (SPI0) ---
spi = SPI(0, baudrate=40000000, sck=Pin(18), mosi=Pin(19))
display = Display(
    spi,
    dc=Pin(21),
    cs=Pin(17),
    rst=Pin(20),
    width=240,
    height=320,
    rotation=0
)

# --- 2. Setup Push Button (GP15 to GND) ---
button = Pin(15, Pin.IN, Pin.PULL_UP)
current_mode = 0
mode_changed = True
last_press_time = 0
DEBOUNCE_MS = 200  # Ignore contact bounce within 200 ms

def on_button_press(pin):
    global current_mode, mode_changed, last_press_time
    now = time.ticks_ms()
    if time.ticks_diff(now, last_press_time) > DEBOUNCE_MS:
        last_press_time = now
        current_mode = (current_mode + 1) % 3  # Cycle: 0 -> 1 -> 2 -> 0
        mode_changed = True

# Trigger when button pulls the pin from HIGH to LOW
button.irq(trigger=Pin.IRQ_FALLING, handler=on_button_press)

# --- 3. Color Palette (RGB565) ---
PALETTE = {
    '.': color565(0, 0, 0),        # Black
    'Y': color565(255, 220, 0),    # Bright Yellow (Sun)
    'O': color565(255, 140, 0),    # Orange (Sun Rays)
    'W': color565(240, 248, 255),  # Cloud White
    'G': color565(150, 165, 180),  # Cloud Shadow Gray
    'B': color565(60, 160, 255),   # Rain Blue
    'C': color565(180, 240, 255),  # Snow Cyan/White
}

# --- 4. Animated Weather Frames (12x12 Grids) ---
SUN_FRAMES = [
    [
        ".....O......",
        ".O...O...O..",
        "..O.YYY.O...",
        "...YYYYY....",
        "..YYYYYYY...",
        "OO.YYYYY.OO.",
        "..YYYYYYY...",
        "...YYYYY....",
        "..O.YYY.O...",
        ".O...O...O..",
        ".....O......",
        "............",
    ],
    [
        "............",
        "..O..O..O...",
        "....YYY.....",
        "..YYYYYYY...",
        ".OYYYYYYYO..",
        "..YYYYYYY...",
        ".OYYYYYYYO..",
        "..YYYYYYY...",
        "....YYY.....",
        "..O..O..O...",
        "............",
        "............",
    ]
]

RAIN_FRAMES = [
    [
        "............",
        "....WWWW....",
        "..WWWWWWWW..",
        ".WWWWWWWWWW.",
        "WWGGGGGGGGWW",
        ".GGGGGGGGGG.",
        "..B...B...B.",
        "............",
        ".B...B...B..",
        "............",
        "....B...B...",
        "............",
    ],
    [
        "............",
        "....WWWW....",
        "..WWWWWWWW..",
        ".WWWWWWWWWW.",
        "WWGGGGGGGGWW",
        ".GGGGGGGGGG.",
        "............",
        "..B...B...B.",
        "............",
        ".B...B...B..",
        "............",
        "....B...B...",
    ],
    [
        "............",
        "....WWWW....",
        "..WWWWWWWW..",
        ".WWWWWWWWWW.",
        "WWGGGGGGGGWW",
        ".GGGGGGGGGG.",
        "....B...B...",
        "............",
        "..B...B...B.",
        "............",
        ".B...B...B..",
        "............",
    ]
]

SNOW_FRAMES = [
    [
        "............",
        "....WWWW....",
        "..WWWWWWWW..",
        ".WWWWWWWWWW.",
        "WWGGGGGGGGWW",
        ".GGGGGGGGGG.",
        ".C...C...C..",
        "............",
        "...C...C..C.",
        "............",
        "..C...C.....",
        "............",
    ],
    [
        "............",
        "....WWWW....",
        "..WWWWWWWW..",
        ".WWWWWWWWWW.",
        "WWGGGGGGGGWW",
        ".GGGGGGGGGG.",
        "............",
        "..C...C...C.",
        "............",
        ".C...C...C..",
        "............",
        "....C...C...",
    ]
]

WEATHER_MODES = [SUN_FRAMES, RAIN_FRAMES, SNOW_FRAMES]

# --- 5. Renderer ---
def draw_pixel_art(icon, x_start, y_start, scale=14):
    for row_idx, row in enumerate(icon):
        for col_idx, char in enumerate(row):
            color = PALETTE.get(char, 0x0000)
            x = x_start + (col_idx * scale)
            y = y_start + (row_idx * scale)
            display.fill_rectangle(x, y, scale, scale, color)

# --- 6. Main Animation Loop ---
frame_idx = 0
last_frame_time = 0
FRAME_DELAY_MS = 250  # Lower number = faster rain (e.g., 150)

while True:
    if mode_changed:
        mode_changed = False
        frame_idx = 0
        display.clear()
        last_frame_time = 0  # Force immediate draw of the new weather

    now = time.ticks_ms()
    if time.ticks_diff(now, last_frame_time) >= FRAME_DELAY_MS:
        last_frame_time = now
        frames = WEATHER_MODES[current_mode]
        frame = frames[frame_idx % len(frames)]
        draw_pixel_art(frame, 36, 76, scale=14)
        frame_idx += 1

    time.sleep_ms(10)  # Short yield so CPU stays responsive