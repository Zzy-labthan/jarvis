from datetime import datetime
import os

while True:
    comando = input("Jarvis > ").lower()

    if comando == "hola":
        print("Hola, soy Jarvis")

    elif comando == "hora":
        print(datetime.now())

    elif comando == "whatsapp":
        os.system("am start -n com.whatsapp/.Main")
        print("Abriendo WhatsApp...")

    elif comando == "youtube":
        os.system("am start -a android.intent.action.VIEW -d https://youtube.com")
        print("Abriendo YouTube...")

    elif comando == "chrome":
        os.system("am start -n com.android.chrome/com.google.android.apps.chrome.Main")
        print("Abriendo Chrome...")

    elif comando == "calculadora":
        os.system("am start -n com.sec.android.app.popupcalculator/.Calculator")
        print("Abriendo Calculadora...")


    elif comando == "salir":
        print("Apagando Jarvis...")
        break

    else:
        print("No entiendo ese comando")
