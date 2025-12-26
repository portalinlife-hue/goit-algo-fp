class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        if not self.head:
            self.head = Node(data)
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = Node(data)

    # 1.1 Реверсування списку (зміна посилань)
    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    # 1.2 Сортування вставками
    def insertion_sort(self):
        sorted_head = None
        current = self.head
        while current:
            next_node = current.next
            sorted_head = self._sorted_insert(sorted_head, current)
            current = next_node
        self.head = sorted_head

    def _sorted_insert(self, head_ref, new_node):
        if not head_ref or head_ref.data >= new_node.data:
            new_node.next = head_ref
            return new_node
        else:
            current = head_ref
            while current.next and current.next.data < new_node.data:
                current = current.next
            new_node.next = current.next
            current.next = new_node
        return head_ref

    def print_list(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

# 1.3 Об'єднання двох відсортованих списків
def merge_sorted_lists(list1, list2):
    dummy = Node()
    tail = dummy
    
    cur1 = list1.head
    cur2 = list2.head
    
    while cur1 and cur2:
        if cur1.data <= cur2.data:
            tail.next = cur1
            cur1 = cur1.next
        else:
            tail.next = cur2
            cur2 = cur2.next
        tail = tail.next
    
    tail.next = cur1 or cur2
    
    res = LinkedList()
    res.head = dummy.next
    return res

# Перевірка роботи
list_a = LinkedList()
for val in [10, 1, 5]: list_a.append(val)
list_b = LinkedList()
for val in [3, 7, 2]: list_b.append(val)

print("Список А до сортування:")
list_a.print_list()
list_a.insertion_sort()
print("Список А після сортування:")
list_a.print_list()

list_b.insertion_sort()
merged = merge_sorted_lists(list_a, list_b)
print("Результат злиття А і B:")
merged.print_list()