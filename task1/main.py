class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        
        current.next = new_node
    
    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        
        return result
    
    def print_list(self):
        print(self.to_list())



    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    def sort(self):
        self.head = self._merge_sort(self.head)
    
    def _merge_sort(self, head):
        if not head or not head.next:
            return head
        
        middle = self._get_middle(head)
        next_to_middle = middle.next
        middle.next = None

        left = self._merge_sort(head)
        right = self._merge_sort(next_to_middle)

        return self._sorted_merge(left, right)

    
    def _get_middle(self, head):
        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        return slow
    
    def _sorted_merge(self, a, b):
        if not a:
            return b
        if not b:
            return a
        
        if a.data <= b.data:
            result = a
            result.next = self._sorted_merge(a.next, b)
        else:
            result = b
            result.next = self._sorted_merge(a, b.next)

        return result


def merge_two_sorted_lists(l1, l2):
    dummy = Node(0)
    tail = dummy

    while l1 and l2:
        if l1.data <= l2.data:
            tail.next = l1
            l1 = l1.next
        else: 
            tail.next = l2
            l2 = l2.next
        tail = tail.next

    if l1:
        tail.next = l1
    if l2:
        tail.next = l2
    
    return dummy.next



# Створюємо список
lst = SinglyLinkedList()
for value in [4, 2, 5, 1, 3]:
    lst.append(value)

print("Оригінал:")
lst.print_list()

# Реверс
lst.reverse()
print("Після реверсу:")
lst.print_list()

# Сортування
lst.sort()
print("Після сортування:")
lst.print_list()


# Другий список
lst2 = SinglyLinkedList()
for value in [0, 6, 7]:
    lst2.append(value)

# Злиття
merged_head = merge_two_sorted_lists(lst.head, lst2.head)

# Друк результату
merged_list = SinglyLinkedList()
merged_list.head = merged_head

print("Після злиття двох відсортованих:")
merged_list.print_list()
