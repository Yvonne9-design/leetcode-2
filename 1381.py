1381. Design a Stack With Increment Operation

class CustomStack:
    """
    Implements a stack with a fixed maximum size and an increment operation 
    that adds a value to the bottom 'k' elements.
    """

    def __init__(self, maxSize: int):
        # The internal list acts as the stack data structure.
        self.stack = []
        # Store the maximum allowable size of the stack.
        self.maxSize = maxSize

    def push(self, x: int) -> None:
        """
        Pushes an element onto the stack if the size is less than maxSize.
        """
        if len(self.stack) < self.maxSize:
            self.stack.append(x)

    def pop(self) -> int:
        """
        Pops and returns the element at the top of the stack. 
        Returns -1 if the stack is empty.
        """
        if not self.stack:
            return -1
        return self.stack.pop()

    def increment(self, k: int, val: int) -> None:
        """
        Increments the bottom min(k, size) elements of the stack by val.
        """
        # We iterate only up to the minimum of k (the requested count) 
        # and the current size of the stack.
        limit = min(k, len(self.stack))
        for i in range(limit):
            self.stack[i] += val

