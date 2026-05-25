from enum import Enum

class State(Enum):
    COMPLETE = "complete"
    ERROR = "error"
    PENDING = "pending"


class UserInput:
    def __init__(self):
        self.state = State.PENDING

    def get_state(self):
        return self.state


# user = UserInput()

# user.state = State.ERROR

# print(user.get_state())

# print(True + True + True)




def fib (n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n-1) + fib(n-2)


