def lunghezza_parole(a):
    return [len(l) for l in a]

parole = ["ciao", "pallottola", "cicala"]
b = lunghezza_parole(parole)
print("le parole sono:", parole)
print("il numero di lettere è:", b)