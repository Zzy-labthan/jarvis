#!/data/data/com.termux/files/usr/bin/bash

termux-tts-speak "Hola, soy Jarvis"

while true
do
    read -p "Tú: " texto

    if [ "$texto" = "hola" ]; then
        termux-tts-speak "Hola Cain"
    elif [ "$texto" = "hora" ]; then
        termux-tts-speak "Son las $(date +%H:%M)"
    elif [ "$texto" = "salir" ]; then
        termux-tts-speak "Hasta luego"
        break
    else
        termux-tts-speak "No entendí el comando"
    fi
done
