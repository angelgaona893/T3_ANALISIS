def imprimir(mat):
    for f in mat:
        print(f)
    print()


def validar(lab, f, c, res, vidas):

    if f < 0 or f >= len(lab):
        return False

    if c < 0 or c >= len(lab[0]):
        return False

    if res[f][c] == 1:
        return False

    if lab[f][c] == 0:
        return False

    valor = lab[f][c]

    if valor == -1 and vidas <= 1:
        return False

    if valor == -2 and vidas <= 2:
        return False

    return True


def laberinto(lab, res, f, c, vidas):

    if validar(lab, f, c, res, vidas):

        valor = lab[f][c]

        if valor == -1:
            vidas -= 1

        elif valor == -2:
            vidas -= 2

        res[f][c] = 1

        print("Posicion:", f, c, " Vidas:", vidas)
        imprimir(res)

      
        if f == 0 and c == 0:
            return True

        if laberinto(lab, res, f + 1, c, vidas):
            return True

        elif laberinto(lab, res, f, c + 1, vidas):
            return True

        elif laberinto(lab, res, f - 1, c, vidas):
            return True

        elif laberinto(lab, res, f, c - 1, vidas):
            return True

        else:
            res[f][c] = 0
            return False

    else:
        return False


lab = [
    [1, 1, 1, 1, 0, 1, 1, 1, 1],      # F
    [-2, 0, 0, -1, 0, 1, 0, 1, 0],
    [1, 1, 0, 1, 1, 1, 0, 1, 0],
    [0, 1, 0, -1, 0, 0, 0, -1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 0],
    [-1, 0, 0, 0, 0, 0, 0, 1, 1],
    [1, 1, 1, 1, -1, 1, 1, 1, 0],
    [1, 0, 0, 1, 0, 1, 0, 1, 0],
    [1, 1, -1, 1, 1, 1, 0, 1, 1]      # I
]

print("Laberinto:")
imprimir(lab)

res = [[0 for _ in range(9)] for _ in range(9)]

vidas = 3

if laberinto(lab, res, 8, 0, vidas):

    print("El raton logro escapar")
    print("Camino Final:")

    imprimir(res)

else:

    print("No existe camino valido")