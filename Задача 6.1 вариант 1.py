class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None
    
    def add_to_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    
    def display(self):
        if self.head is None:
            print("Список пуст")
            return
        current = self.head
        while current:
            print(current.data, end=" => ")
            current = current.next
        print("None")

sll = SinglyLinkedList()

print("Введите числа для добавления в начало списка")
print("Для завершения введите 'stop'")

while True:
    user_input = input("Введите число: ")
    if user_input.lower() == 'stop':
        break
    try:
        number = int(user_input)
        sll.add_to_beginning(number)
        print(f"Добавлено: {number}")
        print("Текущий список:", end=" ")
        sll.display()
    except ValueError:
        print("Ошибка: введите целое число или 'stop'")

print("\nИтоговый список:")
sll.display()
