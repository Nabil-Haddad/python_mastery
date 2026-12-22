# What you write
def countdown(n):
    print("start")
    while n > 0:
        yield n
        n -= 1
    print("end")


# Roughly the same thing by hand
class CountdownGenerator:
    def __init__(self, n):
        self.n = n               # saved local variable
        self.state = "start"     # saved position in the code

    def __iter__(self):
        return self

    def __next__(self):
        if self.state == "start":
            self.state = "looping"
        elif self.state == "looping":
            self.n -= 1          # resume on the line after yield
        if self.state == "done" or self.n <= 0:
            self.state = "done"
            raise StopIteration
        return self.n            # this is the "yield n"