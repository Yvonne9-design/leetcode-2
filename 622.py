622. Design a Circular Queue

class MyCircularQueue:
    """
    Implements a fixed-size circular queue using a list and modular arithmetic.
    """

    def __init__(self, k: int):
        # The list to store queue elements, initialized to None.
        self.data = [None] * k
        # Maximum capacity of the queue.
        self.capacity = k
        # Pointer to the front element index.
        self.head = 0
        # Current number of elements in the queue.
        self.count = 0

    def enQueue(self, value: int) -> bool:
        """
        Inserts an element into the circular queue. Returns True if the operation is successful.
        """
        if self.isFull():
            return False
        
        # Calculate the index for the new element.
        # It's 'head' + 'count', modulo 'capacity'.
        insert_index = (self.head + self.count) % self.capacity
        self.data[insert_index] = value
        self.count += 1
        return True

    def deQueue(self) -> bool:
        """
        Deletes an element from the circular queue. Returns True if the operation is successful.
        """
        if self.isEmpty():
            return False
        
        # Advance the head pointer circularly.
        self.head = (self.head + 1) % self.capacity
        self.count -= 1
        return True

    def Front(self) -> int:
        """
        Gets the front item from the queue. Returns -1 if the queue is empty.
        """
        if self.isEmpty():
            return -1
        return self.data[self.head]

    def Rear(self) -> int:
        """
        Gets the last item from the queue. Returns -1 if the queue is empty.
        """
        if self.isEmpty():
            return -1
        
        # The rear index is calculated from the head and count.
        # Note the '- 1' because count is the total number of elements.
        rear_index = (self.head + self.count - 1) % self.capacity
        return self.data[rear_index]

    def isEmpty(self) -> bool:
        """
        Checks whether the circular queue is empty.
        """
        return self.count == 0

    def isFull(self) -> bool:
        """
        Checks whether the circular queue is full.
        """
        return self.count == self.capacity