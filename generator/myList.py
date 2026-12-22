class MyList:
    def __init__(self, *items):
        self.items = list(items)

    def __iter__(self):          # yield makes this return a NEW generator
        for item in self.items:
            yield item