// Pin assignments matching the die layout
const int ledPins[7] = {2, 3, 4, 5, 6, 7, 8};
// Index map: 0=TL(D2), 1=TR(D3), 2=ML(D4), 3=C(D5), 4=MR(D6), 5=BL(D7), 6=BR(D8)

const int buttonPin = 9;

// 1 = ON, 0 = OFF for each face (1 through 6)
const byte dicePatterns[6][7] = {
  {0, 0, 0, 1, 0, 0, 0}, // 1: Center only
  {0, 1, 0, 0, 0, 1, 0}, // 2: Top-Right, Bottom-Left
  {0, 1, 0, 1, 0, 1, 0}, // 3: Diagonal with Center
  {1, 1, 0, 0, 0, 1, 1}, // 4: Four corners
  {1, 1, 0, 1, 0, 1, 1}, // 5: Four corners + Center
  {1, 1, 1, 0, 1, 1, 1}  // 6: Left & Right columns
};

void setup() {
  for (int i = 0; i < 7; i++) {
    pinMode(ledPins[i], OUTPUT);
  }
  // Use internal pull-up resistor: button reads HIGH when open, LOW when pressed
  pinMode(buttonPin, INPUT_PULLUP);

  // Seed random number generator with floating analog pin noise
  randomSeed(analogRead(A0));

  // Show a quick startup pattern (shows '6')
  displayFace(6);
}

void loop() {
  // Trigger roll when button is pressed (LOW)
  if (digitalRead(buttonPin) == LOW) {
    delay(20); // Simple debounce
    if (digitalRead(buttonPin) == LOW) {
      rollDice();
      // Wait until button is released so it doesn't continuously re-roll
      while (digitalRead(buttonPin) == LOW) {
        delay(10);
      }
    }
  }
}

void rollDice() {
  int totalRolls = random(14, 22); // Random number of animation frames
  int currentDelay = 50;           // Starting speed (ms)
  int lastFace = 0;

  for (int i = 0; i < totalRolls; i++) {
    int face;
    // Avoid showing the same number twice in a row during the animation
    do {
      face = random(1, 7);
    } while (face == lastFace);
    lastFace = face;

    displayFace(face);
    delay(currentDelay);

    // Gradually slow down the rolling animation
    if (i > totalRolls / 2) {
      currentDelay += 35;
    } else {
      currentDelay += 10;
    }
  }

  // Final result
  int finalNumber = random(1, 7);
  displayFace(finalNumber);

  // Optional: brief double-blink on the final landed number
  delay(120);
  clearLeds();
  delay(100);
  displayFace(finalNumber);
}

void displayFace(int number) {
  for (int i = 0; i < 7; i++) {
    digitalWrite(ledPins[i], dicePatterns[number - 1][i]);
  }
}

void clearLeds() {
  for (int i = 0; i < 7; i++) {
    digitalWrite(ledPins[i], LOW);
  }
}