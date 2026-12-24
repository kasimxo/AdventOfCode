"""
Okey, mi planteamiento inicial era incorrecto.

Simplemente tengo que buscar la distancia entre cada nodo al destino.
Y después calcular las coordenadas posibles a esa misma distancia.

Al hacerlo con tres puntos y buscar intersecciones, terminas con una única posición válida.
"""
file = open("../../input.txt")

INPUT = file.readlines()

TEST = False

INPUT_TEST = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

lines = INPUT

if TEST:
    lines = INPUT_TEST.split("\n")

unique_nodes = {}

for line in lines:
    clean_line = line.replace("\n", "")

    parts = clean_line.split("-")
    origin = parts[0]
    ends = parts[1].split(",")

    if unique_nodes.get(origin) is None:
        unique_nodes[origin] = set(ends)
    else:
        unique_nodes[origin] = unique_nodes[origin].union(set(ends))        

    for end in ends: 
        if unique_nodes.get(end) is None:
            unique_nodes[end] = set([origin])
        else:
            unique_nodes[end] = unique_nodes[end].union(set([origin]))

# Ahora mismo ya tenemos absolutamente mapeado todo

NODES_COORDS = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
    "4": (32, 32),
    "5": (54, 66)
}

NODES_COORDS_TEST = {
    "1": (11, 20),
    "2": (10, 22),
    "3": (12, 20)
}

if TEST == True:
    NODES_COORDS = NODES_COORDS_TEST

initial_nodes = NODES_COORDS.keys() # En lugar de empezar en las esquinas, empezamos en los nodos 1, 2, 3 

distances = [] # todos los nodos a distancia MAX_DISTANCE de cada esquina, con el intersect lo sacamo

TARGET_NODE = "2026" 

TARGET_NODE_TEST = "7"

if TEST:
    TARGET_NODE = TARGET_NODE_TEST

for initial_node in initial_nodes:
    # Aquí vamos a comenzar a recorrer todo el 'mapa' paso a paso (dijistra) hasta la distancia máxima
    cache = set(initial_node) # nodos que ya hemos visto, para no volver a visitar
    nodes = [initial_node] # los nodos que están en la rotación actual

    calculating = True

    dist_manhattan = 1 # Vamos a ir calculando la distancia a target

    while calculating: # iteramos hasta que encontremos el nodo
        new_nodes = []
        for node in nodes: # iteramos por todos los nodos en la rotación actual
            conn = unique_nodes.get(node) # nodos a los que está conectado
            not_seen = conn.difference(cache) # filtramos los que ya hemos visto
            if TARGET_NODE in not_seen:
                distances.append((initial_node, dist_manhattan))
                calculating = False
                break
            else:
                new_nodes.extend(not_seen) # los incluimos a la nueva rotación
                cache = cache.union(not_seen) # los incluimos a los ya vistos
        
        dist_manhattan += 1 # Una ronda más, incrementamos la distancia
        nodes = new_nodes

print(distances) # Con esto ya tengo la distancia manhattan entre cada uno de los nodos y el target
# Ahora tengo que calcular coordenadas


candidates = []
# Wait, es posible que esté confundiendo algún signo?
# No debería, la distancia manhattan es un absoluto, no tiene signo en este caso
for (k, v) in distances:
    _coords = NODES_COORDS[k]
    # print("\n", k, " ", _coords, sep="")
    pos = set()
    for x in range(0, v +1):
        y = v - x
        # print(x, y)
        pos.add(f"{_coords[0] + x},{_coords[1] + y}")
        pos.add(f"{_coords[0] - x},{_coords[1] - y}")
        pos.add(f"{_coords[0] + x},{_coords[1] - y}")
        pos.add(f"{_coords[0] - x},{_coords[1] + y}")

    candidates.append(pos)

for i in range(0, len(candidates)):
    print(f"Candidate {i} length: {len(candidates[i])}")
    a = [*candidates[i]]
    a.sort()
    # print(a)

# print(candidates)

inter = candidates[0]

for candidate in candidates:
    inter = inter.intersection(candidate)

final = [*inter]
final.sort()
print(f"Target node: {TARGET_NODE}, coords: {final}")

# Lista de coords candidatas:
"""
'29,36', <- no

'30,37', <- no
'31,38', 
'32,39', 
'33,40', 
'34,41', 
'35,42', 
'36,43', 
'37,44', 
'38,45', 
'39,46', 
'40,47', <- wtf, no es
'41,48', 
'42,49', 
'43,50', 
'44,51', 
'45,52', 
'46,53', 
'47,54'


"""