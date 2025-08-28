class ArithmeticSolver:
    # Class attribute (shared by all instances)
    operation_type = "Algebraic"

    def __init__(self, a, b, c):
        # Instance attributes (unique to each object)
        self.a = a
        self.b = b
        self.c = c

    # Instance method (solves the expression)
    def solve_expression(self):
        return (self.a + self.b) ** 2 - self.c #(a+b)^2-c

    # Class method (modifies class attribute)
    @classmethod
    def set_operation_type(cls, new_type):
        cls.operation_type = new_type

    # Static method (utility function)
    @staticmethod
    def display_expression():
        print("Expression: (a + b)^2 - c")

# Driver Code
if __name__ == "__main__":
    # Create an instance
    solver = ArithmeticSolver(3, 4, 5)

    # Access class attribute
    print(f"Operation Type: {ArithmeticSolver.operation_type}")

    # Call instance method
    result = solver.solve_expression()
    print(f"Result: {result}")  # (3 + 4)^2 - 5 = 49 - 5 = 44

    # Call class method to update operation type
    ArithmeticSolver.set_operation_type("Polynomial")
    print(f"Updated Operation Type: {ArithmeticSolver.operation_type}")
    print(f"Operation Type: {ArithmeticSolver.operation_type}")
    # Call static method
    ArithmeticSolver.display_expression()