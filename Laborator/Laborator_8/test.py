denumire = "monitor led"
pret_vanzare = 850
cost_achizitie = 650
stoc_initial = 20
stoc_minim = 8
cantitate_comanda = 5

cantitate_comanda = int(input("Cantitate comanda: "))

#Calculați valoarea vânzării, costul de achiziție aferent unităților vândute,
#  profitul și stocul rămas pentru comanda de 5 unități.
valoare_comanda = cantitate_comanda * pret_vanzare
cost_achizitie_comanda = cantitate_comanda * cost_achizitie
profit = valoare_comanda - cost_achizitie_comanda
stoc_ramas = stoc_initial - cantitate_comanda

print("Valoare comanda:" , valoare_comanda)
print("Profit: ", profit)
print(f"Stoc ramas: {stoc_ramas} dupa vanzare a {cantitate_comanda} produse")


if cantitate_comanda <= 0 or cantitate_comanda > stoc_initial:
    print("Cantitate comandata invalida")

#Clasificați stocul după vânzare: EPUIZAT (0), REAPROVIZIONARE (pozitiv, dar sub minim) sau SUFICIENT (altfel).
if stoc_ramas <= 0:
    print("EPUIZAT")
elif stoc_ramas > 0 and stoc_ramas < stoc_minim:
    print("REAPROVIZIONARE")
else:
    print("SUFICIENT")

#Clasificați rezultatul economic ca PROFIT, PRAG DE RENTABILITATE sau PIERDERE, după semnul profitului.
if profit > 0:
    print("PROFIT")
elif profit == 0:
    print("PRAG DE RENTABILITATE")
else: 
    print("PIERDERE")

venit = 0
numar_comenzi_acceptate = 0
numar_unitati_vandute = 0
id_comenzi = []
contor_comanda = 0
#citire cantitate comanda pana se introduce 0
while True:
    contor_comanda +=1
    cantitate_comanda = int(input("Cantitate comanda noua: "))
    if cantitate_comanda == 0:
        break
    #verific comanda
    if cantitate_comanda > 0 and cantitate_comanda <= stoc_ramas:
        numar_comenzi_acceptate += 1
        id_comenzi.append(contor_comanda)
        numar_unitati_vandute += cantitate_comanda
        stoc_ramas = stoc_ramas - cantitate_comanda
        venit = venit + cantitate_comanda * pret_vanzare
        profit += (cantitate_comanda*pret_vanzare - cantitate_comanda*cost_achizitie)

print("Numar comenzi acceptate: ", numar_comenzi_acceptate)
print("Numar unitati vandute: ", numar_unitati_vandute)
print("Venit total: ", venit)
print("Profit total: ", profit)
print("Stoc ramas:", stoc_ramas)

print(id_comenzi)
for id in id_comenzi:
    print("Comanda ok cu id =  ", id)


def normalizare_nume(nume_produs):
    return nume_produs.strip().upper()

print("Denumire produs: ", normalizare_nume(denumire))






