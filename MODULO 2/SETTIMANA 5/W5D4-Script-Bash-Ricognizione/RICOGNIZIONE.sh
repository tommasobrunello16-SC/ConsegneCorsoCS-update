#!/bin/bash
risp1=""
risp2=""
risp3=""

#MENU
echo "-----------------------"
echo "SCRIPT DI RICOGNIZIONE"
echo "-----------------------"

while true; do
        echo "Inserire subnet da analizzare"
                read risp1
        echo "La subnet inserita e' corretta? y/n"
        echo $risp1
                read risp2
        if [ "$risp2" = "y" ]; then
        break
fi
done

#SECONDA PARTE
subnet_file="${risp1//\//_}"

while true; do
        echo "procedere con la scansione della subnet? y/n"
                read risp3
        if [ "$risp3" = "y" ]; then
        break
fi
done

echo "Inserire nome file di salvataggio"
        read savename

nmap -sV "$risp1" -oN "${savename}_${subnet_file}.txt" 

        cat "${savename}_${subnet_file}.txt"