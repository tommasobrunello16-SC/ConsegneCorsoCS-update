#figure
nome_quadrato = "Quadrato"
nome_cerchio = "Cerchio"
nome_rettangolo = "Rettangolo"
nome_exit = "EXIT"
testo_scelta_figura = "Scegliere la figura:"
nome_pentagono = "Pentagono"
#___________________________________________

print ("")
print ("CALCOLATORE DI PERIMETRO updated")
print ("")
#input
print ("scegliere la versione:")
print ("1.", "V1.0")
print ("2.", "V2.0")
scelta_versione = int (input ())
print ("________________")

#V1.0
if (scelta_versione == 1):
	print ("VERSIONE 1.0")
	print (testo_scelta_figura)
	print ("1.", nome_quadrato)
	print ("2.", nome_cerchio)
	print ("3.", nome_rettangolo)
	print ("4.", nome_exit)
	scelta_figura_v1 = int (input ())
	print ("________________")

	if (scelta_figura_v1 == 1):
		lato = float (input ("Inserire la misura del lato (cm):"))
		perimetro_quadrato = (lato*4) 
		print ("Il perimetro del quadrato è:", perimetro_quadrato)

	elif (scelta_figura_v1 == 2):
		raggio = float (input ("Inserire il raggio:"))
		circonferenza_cerchio = ((2*3.14)*(raggio))
		print ("La circonferenza del cerchio è:", circonferenza_cerchio)

	elif (scelta_figura_v1 == 3):
		base = float (input ("Inserire la misura della base (cm):"))
		altezza = float (input ("Inserire la misura dell'altezza (cm):"))
		perimetro_rettangolo = (base*2+altezza*2)
		print ("Il perimetro del rettangolo è:", perimetro_rettangolo)

	elif (scelta_figura_v1 == 4):
		print ("PROGRAMMA TERMINATO")
		
#V2.0
if (scelta_versione == 2):
	print ("VERSIONE 2.0")
	print (testo_scelta_figura)
	print ("1.", nome_quadrato)
	print ("2.", nome_pentagono)
	print ("3.", nome_rettangolo)
	scelta_figura_v2 = int (input ())
	print ("________________")


#QUADRATO
	if (scelta_figura_v2 == 1):
		lato = float (input ("Inserire la misura del lato (cm):"))
		perimetro_quadrato = (lato*4)
		print ("Il perimetro del quadrato è:", perimetro_quadrato)
		area_quadrato = (lato*lato)
		print ("L'area del quadrato è:", area_quadrato)

		print ("________________")

        #CALCOLO 2
		print ("scegliere la prossima figura:")
		print ("1. pentagono regolare")
		print ("2. rettangolo")
		scelta_prossima = int (input ())
		print ("________________")

		if (scelta_prossima == 1):
			area_pentagono = ((area_quadrato**2)*1.72)
			perimetro_pentagono = (area_quadrato*5)
			print ("L'area del pentagono regolare è:", area_pentagono)
			print ("Il perimetro del pentagono regolare è:", perimetro_pentagono)

		elif (scelta_prossima == 2):
			area_rettangolo = (area_quadrato*(area_quadrato/2))
			perimetro_rettangolo = (area_quadrato*2+(area_quadrato/2)*2)
			print ("L'area del rettangolo è:", area_rettangolo)
			print ("Il perimetro del rettangolo è:", perimetro_rettangolo)
			
#_______________________________________________________________________________________
#PENTAGONO
	if (scelta_figura_v2 == 2):
		lato = float (input ("Inserire la misura del lato (cm):"))
		perimetro_pent = (lato*5)
		print ("Il perimetro del pentagono è:", perimetro_pent)
		area_pent = ((lato**2)*1.72)
		print ("L'area del pentagono è:", area_pent)

		print ("________________")

		#CALCOLO 2
		print ("scegliere la prossima figura:")
		print ("1. quadrato")
		print ("2. rettangolo")
		scelta_prossima = int (input ())
		print ("________________")

		if (scelta_prossima == 1):
			area_quadrato = (area_pent**2)
			print ("L'area del quadrato è:", area_quadrato)
			perimetro_quadrato = (area_pent*4)
			print (perimetro_quadrato)
		
		elif (scelta_prossima == 2):
			area_rettangolo = (area_pent*(area_pent/2))
			print ("l'area del rettangolo è:", area_rettangolo)
			perimetro_rettangolo = ((area_pent*2)+(area_pent/2)*2)
			print ("Il perimetro del rettangolo è:", perimetro_rettangolo)


#_______________________________________________________________________________________
#RETTANGOLO	
	if ( scelta_figura_v2 == 3):
		base = float (input ("inserire la misura della base (cm):"))
		altezza = float (input ("Inserire la misura dell'altezza (cm):"))
		area_rettangolo = (base*altezza)
		print ("L'area del rettangolo è:", area_rettangolo)
		perimetro_rettangolo = ((base*2)+(altezza*2))
		print ("Il perimetro del rettangolo è:", perimetro_rettangolo)

		print ("________________")

		#CALCOLO 2
		print ("scegliere la prossima figura:")
		print ("1. quadrato")
		print ("2. pentagono regolare")
		scelta_prossima = int (input ())
		print ("________________")

		if (scelta_prossima == 1):
			area_quadrato = (area_rettangolo**2)
			print ("l'area del quadrato è:", area_quadrato)
			perimetro_quadrato = (area_rettangolo*4)
			print ("Il perimetro del quadrato è", perimetro_quadrato)

		elif (scelta_prossima == 2):
			area_pentagono = ((area_rettangolo**2)*1.72)
			print("l'area del pentagone regolare è:", area_pentagono)
			perimetro_pentagono = (area_rettangolo*5)
			print ("Il perimetro del pentagono è:", perimetro_pentagono)








