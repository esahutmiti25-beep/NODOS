
from collections import deque

# Paso 1. Crear la clase Nodo
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


# Paso 2. Crear la clase ArbolBinario
class ArbolBinario:
    def __init__(self):
        self.raiz = None

    # Insertar elementos
    def insertar(self, valor):
        self.raiz = self._insertar(self.raiz, valor)

    def _insertar(self, nodo, valor):
        if nodo is None:
            return Nodo(valor)

        if valor < nodo.valor:
            nodo.izquierdo = self._insertar(nodo.izquierdo, valor)

        elif valor > nodo.valor:
            nodo.derecho = self._insertar(nodo.derecho, valor)

        return nodo

    # Buscar elementos
    def buscar(self, valor):
        actual = self.raiz

        while actual is not None:
            if valor == actual.valor:
                return True
            elif valor < actual.valor:
                actual = actual.izquierdo
            else:
                actual = actual.derecho

        return False

    # Recorrido Preorden
    def preorden(self, nodo):
        if nodo is not None:
            print(nodo.valor, end=" ")
            self.preorden(nodo.izquierdo)
            self.preorden(nodo.derecho)

    # Recorrido Inorden
    def inorden(self, nodo):
        if nodo is not None:
            self.inorden(nodo.izquierdo)
            print(nodo.valor, end=" ")
            self.inorden(nodo.derecho)

    # Recorrido Postorden
    def postorden(self, nodo):
        if nodo is not None:
            self.postorden(nodo.izquierdo)
            self.postorden(nodo.derecho)
            print(nodo.valor, end=" ")

    # Recorrido por niveles
    def por_niveles(self):
        if self.raiz is None:
            return

        cola = deque()
        cola.append(self.raiz)

        while cola:
            nodo = cola.popleft()
            print(nodo.valor, end=" ")

            if nodo.izquierdo is not None:
                cola.append(nodo.izquierdo)

            if nodo.derecho is not None:
                cola.append(nodo.derecho)

    # Eliminar elementos
    def eliminar(self, valor):
        self.raiz = self._eliminar(self.raiz, valor)

    def _eliminar(self, nodo, valor):
        if nodo is None:
            return None

        if valor < nodo.valor:
            nodo.izquierdo = self._eliminar(nodo.izquierdo, valor)

        elif valor > nodo.valor:
            nodo.derecho = self._eliminar(nodo.derecho, valor)

        else:
            if nodo.izquierdo is None:
                return nodo.derecho

            if nodo.derecho is None:
                return nodo.izquierdo

            sucesor = nodo.derecho

            while sucesor.izquierdo is not None:
                sucesor = sucesor.izquierdo

            nodo.valor = sucesor.valor

            nodo.derecho = self._eliminar(
                nodo.derecho, sucesor.valor
            )

        return nodo


# Paso 3. Ejecutar y comprobar el programa
arbol = ArbolBinario()

# Insertar valores
for valor in [50, 30, 70, 20, 40, 60, 80]:
    arbol.insertar(valor)

# Mostrar recorridos
print("Preorden:", end=" ")
arbol.preorden(arbol.raiz)

print("\nInorden:", end=" ")
arbol.inorden(arbol.raiz)

print("\nPostorden:", end=" ")
arbol.postorden(arbol.raiz)

print("\nPor niveles:", end=" ")
arbol.por_niveles()

# Comprobar búsqueda
print("\nBuscar 60:", arbol.buscar(60))
print("Buscar 90:", arbol.buscar(90))

# Eliminar el valor 20
arbol.eliminar(20)

# Mostrar árbol después de eliminar
print("\nInorden después de eliminar 20:", end=" ")
arbol.inorden(arbol.raiz)

print()
