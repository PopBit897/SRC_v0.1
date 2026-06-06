#include <Key.h>
#include <Keypad.h>

const byte COL = 4;
const byte ROW = 4;


char keymap[ROW][COL] = {
  {'1','2','3','A'},
  {'4','5','6','B'},
  {'7','8','9','C'},
  {'*','0','#','D'}

};

byte pinR[ROW]= {9,8,7,6};
byte pinC[COL] ={5,4,3,2};

Keypad KEYPAD = Keypad(makeKeymap(keymap),pinR,pinC,ROW,COL);



void setup() {
  Serial.begin(9600);


}

void loop() {
  char K = KEYPAD.getKey();

   
    if  (K == '1'){
      Serial.println("1");
    }
    if  (K == '2'){
      Serial.println("2");
    }
    if  (K == '3'){
      Serial.println("3");
    }
    if  (K == '4'){
      Serial.println("4");
    }
    if  (K == '5'){
      Serial.println("5");
    }
    if  (K == '6'){
      Serial.println("6");
    }
    if  (K == '7'){
      Serial.println("7");
    }
    if  (K == '8'){
       Serial.println("8");
    }
    if  (K == '9'){
      Serial.println("9");
    }
    if  (K == '0'){
      Serial.println("0");
    }
    if  (K == 'A'){
      Serial.println("A");
    }
    if  (K == 'B'){
      Serial.println("B");
    }
    if  (K == 'C'){
      Serial.println("C");
    }
     if  (K == 'D'){
      Serial.println("D");
    }
    if  (K == '*'){
      Serial.println("*");
    }
    if  (K == '#'){
      Serial.println("#");
    }


  }



