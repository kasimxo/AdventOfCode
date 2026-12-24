# Exploración inicial:

# 1579 nodos de origen
# 1681 incluyendo los ends

# Sabemos que es un cuadrado de 41 de lado.* <- resultado de la exploración
# *lo podrías añadir programáticamente en la solución para que funcione para inputs con cuadrados de distinta distancia
# Esto quiere decir que la fila y columna relevante es la 21, ya que tiene 20 filas/columnas a cada lado
# Por tanto, la distancia desde la posición central al lateral del cuadrado es de 20 (20 = distancia a la arista)
# La distancia desde la posición central a las esquinas es igual a la distancia desde la posición central al arista más cercana x 2
# Dicho de otro modo: La posición central está conectada a todo el resto de nodos/posición en una distancia de <20*2
MAX_DISTANCE = 40

# Además, también sabemos que, como máximo, un nodo puede estar conectado a otros cuatro.
# Como no es un grafo direccional, podemos construir un dic: {'origen': 'destino1', 'destino2', 'destino3', 'destino4'}
# Los nodos que no estén conectados a otros 4 (aristas y esquinas) están 'incompletos'. 
# Ejemplo esquina: {'origen': 'destino1', 'destino2'}
# Es decir, completar el que nos dan de input

# Si hacemos eso, después podemos comenzar por las esquinas y ver qué nodos tiene a 'distancia esquina' 
# Con recorrer 3* nos basta
# *Tienen que ser 3 porque no puedes garantizar que las dos primeras esquinas que iteras sean contiguas
# *Si has escogidos esquinas opuestas, van a compartir todos los nodos a distancia esquina

file = open("../../input.txt")

lines = file.readlines()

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
    # Da la impresión de que en algún sitio ha transformado '954' en '9', '5', '4'

    for end in ends: # el fallo está aquí
        if unique_nodes.get(end) is None:
            unique_nodes[end] = set([origin])
        else:
            unique_nodes[end] = unique_nodes[end].union(set([origin]))


# Ahora mismo ya tenemos absolutamente mapeado todo
# Vamos a localizar las esquinas

corners = []

for (k, v) in unique_nodes.items():
    if len(v) == 2:
        corners.append(k)

print(corners)

candidates = [] # todos los nodos a distancia MAX_DISTANCE de cada esquina, con el intersect lo sacamo

for corner in corners[0:3]:
    # Aquí vamos a comenzar a recorrer todo el 'mapa' paso a paso (dijistra) hasta la distancia máxima
    cache = set(corner) # nodos que ya hemos visto, para no volver a visitar
    nodes = [corner] # los nodos que están en la rotación actual
    
    for i in range(0, MAX_DISTANCE): # Iteramos todos los pasos hasta MAX_DISTANCE
        new_nodes = []
        for node in nodes: # iteramos por todos los nodos en la rotación actual
            conn = unique_nodes.get(node) # nodos a los que está conectado
            not_seen = conn.difference(cache) # filtramos los que ya hemos visto
            new_nodes.extend(not_seen) # los incluimos a la nueva rotación
            cache = cache.union(not_seen) # los incluimos a los ya vistos
        if i == MAX_DISTANCE-1: # Último paso, guardamos estos como candidatos
            candidates.append((corner, set(new_nodes))) # Claro, las esquinas opuestas comparten todo
        else:
            nodes = new_nodes

print(candidates)

filtered = candidates[0][1].intersection(candidates[1][1]).intersection(candidates[2][1])
print(filtered)