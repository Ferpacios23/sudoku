"""
Módulo resolvedor de Sudoku
Implementa el algoritmo de backtracking para resolver puzzles de Sudoku
"""

def es_numero_valido(tablero, fila, columna, numero):
    """
    Verifica si un número puede ser colocado en la posición especificada
    según las reglas del Sudoku
    """
    # Verificar la fila
    for i in range(9):
        if tablero[fila][i] == numero:
            return False
    
    # Verificar la columna
    for i in range(9):
        if tablero[i][columna] == numero:
            return False
    
    # Verificar el cuadrante 3x3
    fila_inicio = (fila // 3) * 3
    columna_inicio = (columna // 3) * 3
    
    for i in range(3):
        for j in range(3):
            if tablero[fila_inicio + i][columna_inicio + j] == numero:
                return False
    
    return True

def encontrar_celda_vacia(tablero):
    """
    Encuentra la siguiente celda vacía en el tablero (representada por 0)
    Retorna (fila, columna) si encuentra una celda vacía, None en caso contrario
    """
    for i in range(9):
        for j in range(9):
            if tablero[i][j] == 0:
                return (i, j)
    return None

def solve(tablero):
    """
    Función principal que resuelve el Sudoku usando backtracking
    """
    celda_vacia = encontrar_celda_vacia(tablero)
    
    # Si no hay celdas vacías, el Sudoku está resuelto
    if not celda_vacia:
        return True
    
    fila, columna = celda_vacia
    
    # Probar números del 1 al 9
    for numero in range(1, 10):
        if es_numero_valido(tablero, fila, columna, numero):
            # Asignar el número si es válido
            tablero[fila][columna] = numero
            
            # Llamar recursivamente para continuar resolviendo
            if solve(tablero):
                return True
            
            # Si la asignación no lleva a una solución, retroceder (backtrack)
            tablero[fila][columna] = 0
    
    # Si ningún número es válido, retornar False para trigger backtracking
    return False

def imprimir_tablero(tablero):
    """
    Función auxiliar para imprimir el tablero de forma legible
    """
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("- - - - - - - - - - -")
        
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            
            if j == 8:
                print(tablero[i][j])
            else:
                print(str(tablero[i][j]) + " ", end="")

# Ejemplo de uso para testing
if __name__ == "__main__":
    # Tablero de ejemplo (0 representa celdas vacías)
    tablero_ejemplo = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]
    
    print("Tablero inicial:")
    imprimir_tablero(tablero_ejemplo)
    
    if solve(tablero_ejemplo):
        print("\nTablero resuelto:")
        imprimir_tablero(tablero_ejemplo)
    else:
        print("\nNo se pudo resolver el Sudoku")