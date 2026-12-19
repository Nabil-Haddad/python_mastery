from myListIterator import MyListIterator
# Your own class with the __iter__ hook

class MyList():
    def __init__(self, *items):
        self.items = list(items)

    def __iter__(self):
        return MyListIterator(self.items)