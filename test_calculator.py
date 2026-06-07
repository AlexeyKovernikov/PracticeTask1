import unittest

class Calculator:

    def __init__(self):
        self.formula = "0"

    def press(self, operation: str):
        if operation == "C":
              self.formula = ""
        elif operation == "DEL":
            self.formula = self.formula[:-1]
        elif operation == "X^2":
            self.formula = str((eval(self.formula)) ** 2)
        elif operation == "=":
            self.formula = str(eval(self.formula))
        else:
            if self.formula == "0":
                self.formula = ""
            self.formula += operation

        if self.formula == "":
            self.formula = "0"

    def get_display(self) -> str:
        return self.formula


class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calc = Calculator()

    # TC-01: при запуске дисплей должен показывать «0»
    def test_TC01_initial_display(self):
        self.assertEqual(self.calc.get_display(), "0")

    # TC-02: сложение 2 + 3 = 5
    def test_TC02_addition(self):
        for btn in ["2", "+", "3", "="]:
            self.calc.press(btn)
        self.assertEqual(self.calc.get_display(), "5")

    # TC-03: умножение 5 * 4 = 20
    def test_TC03_multiplication(self):
        for btn in ["5", "*", "4", "="]:
            self.calc.press(btn)
        self.assertEqual(self.calc.get_display(), "20")

    # TC-04: деление 9 / 3 = 3.0
    def test_TC04_division(self):
        for btn in ["9", "/", "3", "="]:
            self.calc.press(btn)
        self.assertEqual(self.calc.get_display(), "3.0")

    # TC-05: вычитание 7 - 2 = 5
    def test_TC05_subtraction(self):
        for btn in ["7", "-", "2", "="]:
            self.calc.press(btn)
        self.assertEqual(self.calc.get_display(), "5")

    # TC-06: возведение в квадрат 4² = 16
    def test_TC06_square(self):
        self.calc.press("4")
        self.calc.press("X^2")
        self.assertEqual(self.calc.get_display(), "16")

    # TC-07: кнопка C сбрасывает дисплей в «0»
    def test_TC07_clear(self):
        for btn in ["1", "2", "3"]:
            self.calc.press(btn)
        self.calc.press("C")
        self.assertEqual(self.calc.get_display(), "0")

    # TC-08: кнопка DEL удаляет последний символ («123» → «12»)
    def test_TC08_delete(self):
        for btn in ["1", "2", "3"]:
            self.calc.press(btn)
        self.calc.press("DEL")
        self.assertEqual(self.calc.get_display(), "12")

    # TC-09 — БАГ: «5++3» не вызывает ошибку, eval считает это как 5+3=8
    def test_TC09_double_operator_bug(self):
        for btn in ["5", "+", "+", "3", "="]:
            self.calc.press(btn)
        self.assertEqual(
            self.calc.get_display(),
            "Ошибка",
            f"БАГ TC-09: двойной оператор '5++3' не блокируется, "
            f"фактически отображается: {self.calc.get_display()!r}"
        )

    # TC-10 — БАГ: деление на ноль роняет приложение вместо показа ошибки
    def test_TC10_division_by_zero_bug(self):
        for btn in ["5", "/", "0"]:
            self.calc.press(btn)
        try:
            self.calc.press("=")
            result = self.calc.get_display()
        except ZeroDivisionError:
            result = "CRASH"
        self.assertEqual(
            result,
            "Ошибка",
            f"БАГ TC-10: деление на ноль не обработано, "
            f"фактически: {result!r}"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)