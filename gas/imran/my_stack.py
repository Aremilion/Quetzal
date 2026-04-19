class Link:
    def __init__(self, data, next=None):
        """
        Constructs a Link object
        :param data: contains the data
        :param next: pointer to the next link
        """
        self.data = data
        self.next = next

##ADT Stack
class MyStack:

    def __init__(self):
        """
        Initializes an empty stack
        """
        self.top = None

    def isEmpty(self):
        """
        Checks if the stack is empty
        :return: True if stack is empty, False otherwise
        """
        return self.top is None

    def push(self, data):
        """
        Adds data to top of the stack
        :param data: Data to add to top of the stack
        :pre: data is not None (if None is considered invalid)
        :post: size() == old size() + 1
        :post: getTop()[0] == data
        :post: getTop()[1] == True
        :return: True when data was successfully added, False otherwise
        """

        if data is None:
            print("Error: Data cannot be None")
            return False
        old_size = self.__getSize()
        new_link = Link(data)
        new_link.next = self.top
        self.top = new_link
        if old_size + 1 != self.__getSize():
            print("Error: Failed to add data")
            return False
        if self.getTop() != [data, True]:
            print("Error: Failed to add data")
            return False
        return True

    def pop(self):
        """
        Removes and returns the top element of the stack
        :post: size() == old size() - 1 (if not empty)
        :return: [removed_data, True] if successful, [None, False] if stack is empty
        """
        if self.isEmpty():
            return [None, False]
        else:
            old_size = self.__getSize()
            returndata = self.top.data
            self.top = self.top.next
            if old_size - 1 == self.__getSize():
                return [returndata, True]
            print("Error: Failed to remove data")
            return False

    def getTop(self):
        """
        Returns the top element without removing it
        :return: [top_data, True] if stack not empty, [None, False] if empty
        """
        if self.isEmpty():
            return [None, False]
        else:
            return [self.top.data, True]

    def __save(self):
        """
        Saves the stack as a list with top element last (LIFO order)
        :post: Original stack remains unchanged
        :return: List representation of the stack
        """

        size = self.__getSize()
        l = [None] * size
        old_top = self.getTop()
        current = self.top
        index = size-1
        while current is not None:
            l[index] = current.data
            current = current.next
            index -= 1
        if not old_top == self.getTop():
            print("Error: Failed to save data")
            return False
        return l

    def __load(self, data):
        """
        Loads data into the stack, replacing current contents
        :param data: List of elements to load (first element will be at bottom)
        :pre: data is a list (or iterable)
        """
        self.__clear()
        for d in data:
            self.push(d)

    def __clear(self):
        """
        Empties the stack by repeatedly popping elements
        :post: isEmpty() returns True
        :post: size() == 0
        """
        while not self.isEmpty():
            self.pop()
        if not self.isEmpty():
            print("Error: Failed to clear stack")
            return False
        return True

    def __getSize(self):
        """
        Returns the size of the stack
        :return:
        """
        size = 0
        current = self.top
        while current is not None:
            current = current.next
            size += 1
        if not self.isEmpty() and size == 0:
            print("Error: Failed to get size")
            return False
        return size