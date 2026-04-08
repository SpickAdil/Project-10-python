class ExpressionSolver:
    def __init__(self, expression):
        """
        Constructor: Initializes the expression to solve.
        """
        self.expression = expression
        print(f"ExpressionSolver created for: {self.expression}")

    def evaluate(self):
        """
        Evaluate the expression and return the result.
        """
        try:
            result = eval(self.expression)
            return result
        except Exception as e:
            return f"Error in evaluating expression: {e}"

    def __del__(self):
        """
        Destructor: Called when the object is destroyed.
        """
        print(f"ExpressionSolver for '{self.expression}' is being destroyed.")

if __name__ == "__main__":
    expr = input("Enter a mathematical expression (e.g., 2 + 3 * 4): ")
    solver = ExpressionSolver(expr)  
    result = solver.evaluate()
    print(f"Result: {result}")
    del solver  