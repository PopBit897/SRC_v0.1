import serial
import json

import subprocess as sb 
class  Main:
    while True:
        with open('conf.json','r') as file:
              Data_json = json.load(file)
        ports = Data_json['conf'][0]['ports']


        s = serial.Serial(port=ports,baudrate=9600)
        L =  s.readline()

        Line = L.decode(encoding="utf-8")
        Lines = Line.strip()
        print(Lines)

        if Lines == '1':
             K1 =  Data_json['conf'][1]['KEY1']
             sb.Popen(args=K1,shell=True)
             print("1")
             pass
        elif Lines == "2":
             K2 = Data_json['conf'][2]['KEY2']
             sb.Popen(args=K2,shell=True)
        elif Lines == "3":
             K3 = Data_json['conf'][3]['KEY3']
             sb.Popen(args=K3,shell=True)
        elif Lines == "4":
             K4 = Data_json['conf'][4]['KEY4']
             sb.Popen(args=K4,shell=True)
        elif Lines == "5":
             K5 = Data_json['conf'][5]['KEY5']
             sb.Popen(args=K5,shell=True)
        elif Lines == "6":
             K6 = Data_json['conf'][6]['KEY6']
             sb.Popen(args=K6,shell=True)
        elif Lines == "7":
             K7 = Data_json['conf'][7]['KEY7']
             sb.Popen(args=K7,shell=True)
        elif Lines == "8":
             K8 = Data_json['conf'][8]['KEY8']
             sb.Popen(args=K8,shell=True)
        elif Lines == "9":
             K9 = Data_json['conf'][9]['KEY9']
             sb.Popen(args=K9,shell=True)
        elif Lines == "0":
             K0= Data_json['conf'][10]['KEY0']
             sb.Popen(args=K0,shell=True)
        elif Lines == "A":
             KA = Data_json['conf'][11]['KEYA']
             sb.Popen(args=KA,shell=True)
        elif Lines == "B":
             KB = Data_json['conf'][12]['KEYB']
             sb.Popen(args=KB,shell=True)
        elif Lines == "C":
             KC = Data_json['conf'][13]['KEYC']
             sb.Popen(args=KC,shell=True)
        elif Lines == "D":
             KD= Data_json['conf'][14]['KEYD']
             sb.Popen(args=KD,shell=True)
        elif Lines == "#":
             KSH= Data_json['conf'][15]['KEY#']
             sb.Popen(args=KSH,shell=True)
        elif Lines == "*":
             Kh= Data_json['conf'][16]['KEY*']
             sb.Popen(args=Kh,shell=True)

if __name__ == "__main__":
        M = Main()
