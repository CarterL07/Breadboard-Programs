const int ledPin = 3;
const int buttonPin = 2;
const int buzzerPin = 4;

void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
  pinMode(buzzerPin, OUTPUT);
  // Internal pull-up keeps pin HIGH when unpressed, LOW when pressed
  pinMode(buttonPin, INPUT_PULLUP); 

  // Seed random number generator using noise from an unconnected analog pin
  randomSeed(analogRead(A0));

  Serial.println("=== ARDUINO REACTION TIME GAME ===");
  Serial.println("Get ready! Press the button as soon as the LED lights up.");
  Serial.println();
}

void loop() {
  // 1. Wait a random time between 2 and 5 seconds
  int waitTime = random(2000, 5000);
  delay(waitTime);

  // 2. Check if player is holding the button early (cheating!)
  if (digitalRead(buttonPin) == LOW) {
    Serial.println("Too early! Don't hold the button. Restarting...");
    tone(buzzerPin, 200, 300); // Low error beep
    delay(1500);
    return;
  }

  // 3. Turn ON LED and record the exact start time
  digitalWrite(ledPin, HIGH);
  tone(buzzerPin, 1000, 500); // Short start beep
  unsigned long startTime = millis();

  // 4. Wait until the button is pressed (goes LOW)
  while (digitalRead(buttonPin) == HIGH) {
    // Do nothing, just wait
  }

  // 5. Calculate reaction time
  unsigned long reactionTime = millis() - startTime;
  digitalWrite(ledPin, LOW);

  // 6. Print result
  Serial.print("Your reaction time: ");
  Serial.print(reactionTime);
  Serial.println(" ms");

  if (reactionTime < 300) {
    Serial.println("Lightning fast!");
  } else if (reactionTime < 400) {
    Serial.println("Nice reflexes!");
  } else {
    Serial.println("Try again you can beat that!");
  }
  Serial.println("----------------------------------");

  // 7. Pause before the next round
  delay(2000);
}