pattern = "roygbv"

key = "rvbgyo"

prog = ""

"""
Sabemos que siempre se van a ordenar las letras, es decir, nunca va a haber letras desordenadas:

-> rbry: Nunca va a pasar, siempre va a ser más largo ir de r a r

La clave está en cómo haces esa ordenación

Es decir, todo se reduce a cómo puedes ordenar el pattern

Siempre va a ser igual, el pattern al revés:

-> r > v > b > g > y > o

La r es el comienzo siempre porque es la letra desde la que partimos

# From: "groovyyoyo"
# Into: "rvgyyyoooo"

# From: "roygbvroygbvroygbv"
# Into: "rrrvvvbbbgggyyyooo"

La clave para simplificar esto es asumir que cada letra es cantidad que se repite * len(pattern)

Lo único que hay que contar después es el salto entre letras de distinto tipo

len(pattern) - distancia que las separa en el patrón al revés (índice de cada letra)

"""

dict = {}

for c in prog:
    if dict.get(c) is not None:
        dict[c] += 1

    else:
        dict[c] = 1

letters = list(dict.items())
letters.sort(key=lambda x: key.find(x[0]), reverse=False)
distance = 0
last_char = None

for pair in letters:
    if last_char is None:
        last_char = pair[0]

    if pair[1] > 1:
        distance += (pair[1] - 1) * len(pattern)

    if last_char == pair[0]:
        distance += len(pattern)

    if last_char != pair[0]:
        char_dist = key.find(pair[0])  - key.find(last_char)
        distance += len(pattern) - char_dist
        last_char = pair[0]

print(distance)

exit(0)




distance = 0
cur_pos = 0

for c in prog:
    if c == pattern[cur_pos]:
        distance += len(pattern)
    else:
        new_pos = pattern.find(c)
        if new_pos < cur_pos:
            distance += len(pattern) + new_pos - cur_pos
        else:
            distance += new_pos - cur_pos
        cur_pos = new_pos

print(distance)