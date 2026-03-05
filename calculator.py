class Calculator:
    def __init__(self) -> None:
        self.clear()

    def clear(self) -> None:
        self.current = 0.0
        self._pending_op = None
        self._stored = None

    def add(self, a: float, b: float) -> float:
        return a + b

    def subtract(self, a: float, b: float) -> float:
        return a - b

    def multiply(self, a: float, b: float) -> float:
        return a * b

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

    def press_number(self, value: float) -> None:
        self.current = float(value)

    def press_operator(self, op: str) -> None:
        if op not in {"+", "-", "*", "/"}:
            raise ValueError("Unknown operator")
        self._stored = self.current
        self._pending_op = op

    def press_equals(self) -> float:
        if self._pending_op is None or self._stored is None:
            return self.current

        a = self._stored
        b = self.current

        if self._pending_op == "+":
            self.current = self.add(a, b)
        elif self._pending_op == "-":
            self.current = self.subtract(a, b)
        elif self._pending_op == "*":
            self.current = self.multiply(a, b)
        elif self._pending_op == "/":
            self.current = self.divide(a, b)

        self._pending_op = None
        self._stored = None
        return self.current