

class MicroWave:
    def __init__(self):
        self.value = 0

    def number(self, number: int) -> None:
        """
        [A]: When pressed, appends A to the displayed value.
        (If the displayed value was 0, it is replaced with A instead.)
        So, if the screen currently shows 0, pushing [3] once would change
        the value to 3, and pushing it a second time would change
        the value to 33.
        """
        self.value += self.value * 9 + number

    def times(self, number: int) -> None:
        """
        [*A]: When pressed, multiplies the displayed value by A.
        If the screen currently shows 0, pushing [*11] once would
        leave the value as 0; if the screen currently shows 123,
        pushing [*11] would change the value to 1353.
        """
        self.value *= number

    def divide(self, number: int) -> None:
        """
        [/A]: When pressed, divides the displayed value by A,
        rounded down. If the screen currently shows 118,
        pushing [/7] would change the value to 16;
        pushing [/7] again would change the value to 2.
        """
        if number != 0:
            self.value = self.value // number

    def replace(self, A: int, B: int) -> None:
        """
        [A->B]: When pressed, replaces all instances of A
        in the displayed value with B. If the screen currently shows 101,
        pushing [1->8] would change the value to 808. If the screen
        currently shows 0, pushing [0->8] would change the value to 8.
        """
        self.value = int(str(self.value).replace(str(A), str(B)))

    def octal(self) -> None:
        """
        [oct]: When pressed, replaces the displayed value
        with the digits of its octal representation.
        If the screen currently shows 123,
        pushing [oct] would change the value to 173;
        pushing [oct] a second time would change the value to 255.
        """
        self.value = int(str(oct(self.value)[2:]))

    def bksp(self) -> None:
        """
        [bksp]: When pressed, removes the rightmost digit of
        the displayed value. (If the displayed value only had
        one digit, the value becomes 0 instead.) If the screen
        currently shows 26, pushing [bksp] would change the value
        to 2; pushing [bksp] a second time would change the value
        to 0, and pushing [bksp] again would leave the value as 0.
        """
        string = str(self.value)
        if len(string) > 1:
            self.value = int(string[:-1])
        else:
            self.value = 0

    def reset(self) -> None:
        self.value = 0


micro = MicroWave()

combination = 10
"[1->9] [7] [9] [*5] [bksp] [*9] [oct] [/3] [0->4]"


def decodeAction(code: int) -> None:
    if code == 0:
        micro.replace(A=1, B=9)
    elif code == 1:
        micro.number(7)
    elif code == 2:
        micro.number(9)
    elif code == 3:
        micro.times(5)
    elif code == 4:
        micro.bksp()
    elif code == 5:
        micro.times(9)
    elif code == 6:
        micro.octal()
    elif code == 7:
        micro.divide(3)
    elif code == 8:
        micro.replace(0, 4)


values = []
for i in range(combination):
    for j in range(combination):
        for k in range(combination):
            micro.reset()
            decodeAction(i)
            decodeAction(j)
            decodeAction(k)
            if micro.value not in values:
                values.append(micro.value)

#  print(values)
#  print(len(values))
print(sum(values))
