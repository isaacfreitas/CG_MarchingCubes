import numpy as np

# ==========================================
# CAMPO ESCALAR
# ==========================================

SIZE = 30
ISO_LEVEL = 0.0

def sphere_function(x, y, z, radius=10):
    return x*x + y*y + z*z - radius*radius

# Grid volumétrico
field = np.zeros((SIZE, SIZE, SIZE))

center = SIZE // 2

for x in range(SIZE):
    for y in range(SIZE):
        for z in range(SIZE):
            fx = x - center
            fy = y - center
            fz = z - center

            field[x, y, z] = sphere_function(fx, fy, fz)

# ==========================================
# VÉRTICES DO CUBO
# ==========================================

cube_vertices = [
    (0,0,0),
    (1,0,0),
    (1,1,0),
    (0,1,0),
    (0,0,1),
    (1,0,1),
    (1,1,1),
    (0,1,1)
]

# 12 arestas do cubo
edges = [
    (0,1),
    (1,2),
    (2,3),
    (3,0),
    (4,5),
    (5,6),
    (6,7),
    (7,4),
    (0,4),
    (1,5),
    (2,6),
    (3,7)
]

# ==========================================
# INTERPOLAÇÃO
# ==========================================

def interpolate(p1, p2, val1, val2):
    if abs(ISO_LEVEL - val1) < 1e-5:
        return p1

    if abs(ISO_LEVEL - val2) < 1e-5:
        return p2

    if abs(val1 - val2) < 1e-5:
        return p1

    t = (ISO_LEVEL - val1) / (val2 - val1)

    return (
        p1[0] + t * (p2[0] - p1[0]),
        p1[1] + t * (p2[1] - p1[1]),
        p1[2] + t * (p2[2] - p1[2])
    )

# ==========================================
# MARCHING CUBES BÁSICO
# ==========================================

vertices = []
triangles = []

for x in range(SIZE - 1):
    for y in range(SIZE - 1):
        for z in range(SIZE - 1):

            cube = []
            values = []

            # pega os 8 vértices
            for vx, vy, vz in cube_vertices:
                px = x + vx
                py = y + vy
                pz = z + vz

                cube.append((px, py, pz))
                values.append(field[px, py, pz])

            # configura o índice do cubo
            cube_index = 0

            for i in range(8):
                if values[i] < ISO_LEVEL:
                    cube_index |= (1 << i)

            # ignora cubos totalmente vazios
            if cube_index == 0 or cube_index == 255:
                continue

            # versão simplificada:
            # detecta arestas cruzadas
            edge_points = []

            for e0, e1 in edges:
                v0 = values[e0]
                v1 = values[e1]

                if (v0 < ISO_LEVEL) != (v1 < ISO_LEVEL):

                    p = interpolate(
                        cube[e0],
                        cube[e1],
                        v0,
                        v1
                    )

                    edge_points.append(p)

            # triangulação simples
            if len(edge_points) >= 3:

                base_index = len(vertices)

                for p in edge_points:
                    vertices.append(p)

                for i in range(1, len(edge_points)-1):
                    triangles.append((
                        base_index,
                        base_index + i,
                        base_index + i + 1
                    ))

# ==========================================
# RESULTADO
# ==========================================

print("Vertices:", len(vertices))
print("Triangles:", len(triangles))