
int ledPin=8;
int ledPin2=9;
int buzzerPin=7;
unsigned long currentMillis;
unsigned long previousMillis=0;
bool state=false;
char currentCommand= ' ';
void setup() {
  pinMode(ledPin,OUTPUT);
  pinMode(ledPin2,OUTPUT);
  pinMode(buzzerPin,OUTPUT);
  Serial.begin(9600);
 

}

void loop() {
    currentMillis=millis();
    if (Serial.available()>0){
        currentCommand=Serial.read();
    }
       
    if (currentMillis - previousMillis >= 1000) {
        previousMillis = currentMillis;
        state = !state;
        if (currentCommand == 'A') {
        digitalWrite(ledPin, state);
        digitalWrite(buzzerPin, LOW);
        digitalWrite(ledPin2, LOW);
        }
        else if (currentCommand == 'B') {
        digitalWrite(buzzerPin, state);
        digitalWrite(ledPin, LOW);
        digitalWrite(ledPin2, LOW);
        }
        else if (currentCommand == 'C') {
        digitalWrite(ledPin, state);
        digitalWrite(ledPin2, state);
        digitalWrite(buzzerPin, LOW);
        }
    }

}


  
  
  
  
  

 
  
  



