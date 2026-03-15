# Day 3
# Question / Problem Statement
# Detect a cycle in a linked list using Floyd’s Cycle Finding Algorithm.
# If a cycle is detected, remove it.
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
# Adding node
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
# Creating a cycle for testing
    def create_cycle(self):
        temp = self.head
        second = self.head.next
        while temp.next:
            temp = temp.next
        temp.next = second  
    # Detecting and remove cycling
    def detect_and_remove_cycle(self):
        slow = self.head
        fast = self.head
# Detecting cycle
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                print("Cycle Detected")
                self.remove_cycle(slow)
                return
        print("No Cycle Found")
# Removing cycle
    def remove_cycle(self, meeting_point):
        ptr1 = self.head
        while True:
            ptr2 = meeting_point
            while ptr2.next != meeting_point and ptr2.next != ptr1:
                ptr2 = ptr2.next
            if ptr2.next == ptr1:
                break
            ptr1 = ptr1.next
        ptr2.next = None
        print("Cycle Removed")
# Displaying list
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("null")
# Program Execution
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)
# Creating cycle for testing
ll.create_cycle()
# Detecting and remove cycle
ll.detect_and_remove_cycle()
print("List after removing cycle:")
ll.display()
