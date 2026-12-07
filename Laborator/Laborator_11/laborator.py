
VANZARI = [[1200, 1500, 1100, 1700, 1600],
            [900, 1300, 1400, 1200, 1800],
            [2000, 1800, 2100, 1900, 2300],
            [800, 1000, 950, 1100, 1250]]

mesaj = "Laborator "
print(mesaj + str(8))
print(mesaj + " 8")

def afisare_matrice_vanzari(matrice):
    for i in range(len(matrice)):
        print(f"Vanzari magazin {i+1}: ")
        print(matrice[i])
        # for j in range(len(matrice[i])):
        #     print(matrice[i][j])

def get_totaluri_zilnice(matrice):
    totaluri = []
    for j in range(len(matrice[0])):
        total = 0
        for i in range(len(matrice)):
            total += matrice[i][j]
        totaluri.append(total)
    return totaluri

def get_total_magazin(matrice, index):
    if index >= len(matrice):
        return 0
    total = 0
    # return sum(matrice[index])
    for j in range(len(matrice[index])):
        total += matrice[index][j]
    return total

def get_total_magazin_recursiv(matrice, index, j = 0):
    if j >= len(matrice[index]):
        return 0
    total_acum = matrice[index][j] + get_total_magazin_recursiv(matrice, index, j+1)
    return total_acum

def actualizeaza_vanzari(matrice, nume_fisier):
    fiser = open(nume_fisier, "r", encoding="utf-8")
    if fiser.readable():
        for linie in fiser:
            if linie.strip():
                index_magazin, index_zi, valoare = linie.split()
                matrice[int(index_magazin)-1][int(index_zi)-1] = int(valoare)
    fiser.close()


afisare_matrice_vanzari(VANZARI)
totaluri_zilnice = get_totaluri_zilnice(VANZARI)
print("Vanzari totale zilnice", totaluri_zilnice)
print("Vanzari totale magazin 3: ", get_total_magazin(VANZARI,2))
print("Vanzari totale magazin 3: ", get_total_magazin_recursiv(VANZARI,2))
actualizeaza_vanzari(VANZARI,"Laborator_11/vanzari.txt")
afisare_matrice_vanzari(VANZARI)