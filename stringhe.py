#Chiedi una frase e inverti l’ordine delle parole
frase = input("Dimmi la tua frase: ")
parole = frase.split()          # divide in parole
parole_invertite = parole[::-1] # inverte la lista
risultato = " ".join(parole_invertite)

print(risultato)

#Controlla se la frase è un palindromo (ignora spazi e maiuscole)
frase_pulita = frase.lower().replace(" ", "")

print("la tua frase è un palindromo?", frase_pulita == frase_pulita[::-1])