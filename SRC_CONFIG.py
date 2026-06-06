# By PopBit  SRC V0.1_ITA Build 0.1 
import platform 
import os,sys
import json
class src ():
    def __init__(self):
        self.term_ui_Linux()
        pass
    def COM(self):
        pass
    def OS(self):
        OS0 =  platform.system()
        if "Linux" in OS0 :
            self.term_ui_Linux()
        elif "MacX" in OS0:
            print("If your Mac doesn't have Lion OS, then I don't like it. I only like what was developed by the fanatic Steve Jobs — no other CEO appeals to me.")
        pass
    def term_ui_Linux(self):
        print("SRC V0.1 Build:00")    # Max 10 Build
        print("1:Config 2:Info")
        command = input(">> ")
        if "2" in command:
            os.system("clear")
            print("SRC Power By PopBit -Version 0.1-MKFR")
            print(" Enter  exit for return Home ")
            command0 = input(">> ")
            if command0 == "exit":
                self.term_ui_Linux()
        elif "1" in command:
            while True:
                def Jsonino(JsonData,command):
                    Data_F = JsonData
                    c= command
                    with open("conf.json","r") as file:
                        data = json.load(file)
                    for x in data["conf"]:
                        if Data_F in x:
                            x[Data_F] = c
                            break
                    with open("conf.json","w") as file:
                        data=json.dump(data,file,indent=4)
                print("CONFIGURAZIONE SRC")
                print("""+----+----+----+----+
| 1  | 2  | 3  | A  |
+----+----+----+----+
| 4  | 5  | 6  | B  |
+----+----+----+----+
| 7  | 8  | 9  | C  |
+----+----+----+----+
| *  | 0  | #  | D  |
+----+----+----+----+""")
                print("Inserisci il numero ,la lettera e il simbolo che vui programmare  es: * per programmare questo tasto")
                command_conf = input(">> ")
                if "1" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEY1",command=command_json)
                    pass
                elif "2" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEY2",command=command_json)
                    pass
                elif "3" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEY3",command=command_json)
                    pass
                elif "4" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEY4",command=command_json)
                    pass
                elif "5" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEY5",command=command_json)
                    pass
                elif "6" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEY6",command=command_json)
                    pass
                elif "7" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEY7",command=command_json)
                    pass
                elif "8" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEY8",command=command_json)
                    pass
                elif "9" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEY9",command=command_json)
                    pass
                elif "0" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEY0",command=command_json)
                    pass
                elif "A" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEYA",command=command_json)
                    pass
                elif "B" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEYB",command=command_json)
                    pass
                elif "C" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEYC",command=command_json)
                    pass
                elif "D" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEYD",command=command_json)
                    pass
                elif "#" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEY#",command=command_json)

                    pass
                elif "*" in command_conf:
                    print("Inserire  la funzione che volete ES: sudo reboot now(per riavviare il PC)")
                    command_json = input(">> ")
                    Jsonino(JsonData="KEY*",command=command_json)

                    pass
                elif "exit" in command_conf:
                    sys.exit()
                
src()


