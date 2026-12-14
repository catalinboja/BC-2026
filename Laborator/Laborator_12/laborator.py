def citeste_consum(nume_fisier):
    valori = [] 
    fisier = open(nume_fisier,"r")
    if fisier.readable():
        for linie in fisier:
            valori.append(int(linie.strip()))
        fisier.close()
    return valori

def citeste_consum2(nume_fisier):
    valori = []
    with open(nume_fisier, "r") as fisier:
        for linie in fisier:
            valori.append(int(linie.strip()))
    return valori

def afisare(valori):
    print("Valori: ")
    # for i in range(len(valori)):
    #     print("Valoare = ", valori[i])

    for valoare in valori:
        print("Valoare = ", valoare)

def medie(valori):
    suma = 0
    i = 0
    while i < len(valori):
        suma += valori[i]
        i += 1
    if len(valori) == 0:
        return 0
    else:
        return suma / len(valori)

def compara(a, b):
    if a < b:
        print("Valoare A este mai mica")
    else:
        print("Valoare B este mai mica sau sunt egale")

#N - numarul de elemente de ajutat
def total_recursiv(valori, N,  element_curent = 0):
    if element_curent >= N:
        return 0
    else:
        return valori[element_curent] + total_recursiv(valori, N, element_curent + 1)

#N - numarul de elemente de ajutat 
def total_recursiv2(valori, N):
    if N == 0:
        return 0
    else:
        return valori[N-1] + total_recursiv2(valori, N-1)

def maxim_recursiv(valori, N):
    if N == 0:
        return valori[0]
    maxim_anterior = maxim_recursiv(valori, N-1)
    if valori[N-1] > maxim_anterior:
        return valori[N-1]
    else:
        return maxim_anterior

def salveaza(nume_fisier, zile, medie_a, medie_b):
    fisier = open(nume_fisier, "w")
    fisier.write("\n Raport consum")
    fisier.write("\n Medie A:" + str(medie_a))
    fisier.write("\n Medie B:" + str(medie_b))
    fisier.write("\n Zile cu consum sub prag")
    for zi in zile:
        fisier.write("\n Ziua: " +  str(zi))
    fisier.close()
    

consum_a = citeste_consum("Laborator_12/consum_a.txt")
consum_b = citeste_consum2("Laborator_12/consum_b.txt")

print("A:", consum_a)
print("B:", consum_b)
afisare(consum_a)
afisare(consum_b)
print("Medie A:", medie(consum_a))
print("Medie B:", medie(consum_b))

compara(medie(consum_a), medie(consum_b))

print("Suma primelor 3 valori: ", total_recursiv(consum_a,3))
print("Suma primelor 3 valori: ", total_recursiv2(consum_a,3))
print("Maximul primelor 4 valori: ", maxim_recursiv(consum_a, 4))

salveaza("raport.txt",[1,5,8,9], medie(consum_a), medie(consum_b))
