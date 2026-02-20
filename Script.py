class Nodo:
    def __init__(self, operacion):
        self.operacion = operacion
        self.siguiente = None


class ListaCir:
    def __init__(self):
        self.ultimo = None

    def insertar(self, valor):
        nuevo_nodo = Nodo(valor)
        if not self.ultimo:
            self.ultimo = nuevo_nodo
            self.ultimo.siguiente = self.ultimo
        else:
            nuevo_nodo.siguiente = self.ultimo.siguiente
            self.ultimo.siguiente = nuevo_nodo
            self.ultimo = nuevo_nodo

    def recorrer(self):
        if not self.ultimo:
            print("La lista está vacía.")
            return

        actual = self.ultimo.siguiente  # Comenzamos por el primero
        while True:
            print(f"- {actual.operacion}")
            actual = actual.siguiente
            if actual == self.ultimo.siguiente:
                break

    def buscar(self, valor):
        if not self.ultimo:
            return False

        actual = self.ultimo.siguiente
        while True:
            if actual.operacion == valor:
                return True
            actual = actual.siguiente
            if actual == self.ultimo.siguiente:
                break
        return False

    def eliminar_inicio(self):
        if not self.ultimo:
            return

        primero = self.ultimo.siguiente
        if primero == self.ultimo:
            self.ultimo = None
        else:
            self.ultimo.siguiente = primero.siguiente
        print(f"Eliminado: {primero.operacion}")



mi_lista = ListaCir()

operaciones = ["10", "100", "1000", "10000", "100000"]
for op in operaciones:
    mi_lista.insertar(op)

print("Contenido de la lista circular:")
mi_lista.recorrer()

print(f"\n¿Existe '10000' en la lista?: {'Sí' if mi_lista.buscar('10000') else 'No'}")
