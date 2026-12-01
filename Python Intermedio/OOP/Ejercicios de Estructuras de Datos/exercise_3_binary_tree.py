#Para el ejercicio del Binary Tree decidí implementar 
# un Binary Search Tree (BST), ya que permite organizar 
# los nodos siguiendo una regla sencilla: 
# los valores menores se ubican a la izquierda y 
# los mayores o iguales a la derecha. Elegí esta variante 
# porque facilita la inserción de nuevos nodos y permite utilizar 
# el recorrido in-order para imprimir los valores en orden ascendente. 
# Aunque el enunciado no exigía un método de inserción ni un árbol ordenado, 
# consideré que era una buena oportunidad para practicar la conexión entre nodos 
# mediante referencias y la recursividad, respetando las restricciones de no 
# utilizar listas, diccionarios, tuplas ni módulos externos.


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        new_node = Node(value)

        if self.root is None:
            self.root = new_node
            return

        current = self.root

        while True:
            if value < current.value:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left

            else:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right

    def print(self):
        self._in_order(self.root)

    def _in_order(self, node):
        if node is not None:
            self._in_order(node.left)
            print(node.value)
            self._in_order(node.right)


if __name__ == "__main__":
    tree = BinaryTree()

    tree.insert(50)
    tree.insert(30)
    tree.insert(70)
    tree.insert(20)
    tree.insert(40)
    tree.insert(60)
    tree.insert(80)

    print("Binary Tree contents (in-order):")
    tree.print()
