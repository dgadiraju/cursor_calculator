"""
Core Calculator class with mathematical operations and expression evaluation.
"""

import math
import re


class Calculator:
    """Calculator class with basic and advanced mathematical operations."""
    
    def __init__(self):
        """Initialize the calculator."""
        self.current_expression = ""
        self.result = None
    
    def add(self, a: float, b: float) -> float:
        """Add two numbers."""
        return a + b
    
    def subtract(self, a: float, b: float) -> float:
        """Subtract b from a."""
        return a - b
    
    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers."""
        return a * b
    
    def divide(self, a: float, b: float) -> float:
        """Divide a by b."""
        if b == 0:
            raise ValueError("Division by zero is not allowed")
        return a / b
    
    def power(self, base: float, exponent: float) -> float:
        """Raise base to the power of exponent."""
        return base ** exponent
    
    def square_root(self, value: float) -> float:
        """Calculate square root of a number."""
        if value < 0:
            raise ValueError("Square root of negative number is not allowed")
        return math.sqrt(value)
    
    def clear(self):
        """Clear the current expression and result."""
        self.current_expression = ""
        self.result = None
    
    def evaluate_expression(self, expression: str) -> float:
        """
        Evaluate a mathematical expression safely.
        
        Args:
            expression: String containing mathematical expression
            
        Returns:
            Result of the expression evaluation
            
        Raises:
            ValueError: If expression is invalid or contains unsafe operations
        """
        if not expression or expression.strip() == "":
            raise ValueError("Empty expression")
        
        # Remove whitespace
        expression = expression.strip()
        
        # Replace √ with sqrt function call
        expression = expression.replace('√', 'sqrt(')
        # Add closing parenthesis for sqrt if needed
        sqrt_count = expression.count('sqrt(')
        closing_count = expression.count(')')
        if sqrt_count > closing_count:
            expression += ')' * (sqrt_count - closing_count)
        
        # Replace ^ with ** for power operation
        expression = expression.replace('^', '**')
        
        # Validate expression contains only allowed characters
        allowed_chars = r'[0-9+\-*/().\s]|sqrt|pow'
        if not re.match(r'^[0-9+\-*/().\s]+$', expression.replace('sqrt', '').replace('pow', '')):
            # Check for sqrt and pow functions
            if 'sqrt' not in expression and 'pow' not in expression:
                raise ValueError("Invalid characters in expression")
        
        # Replace sqrt( with math.sqrt( for evaluation
        expression = expression.replace('sqrt(', 'math.sqrt(')
        
        try:
            # Evaluate the expression safely
            result = eval(expression, {"__builtins__": {}}, {"math": math})
            
            # Check if result is a number
            if not isinstance(result, (int, float)):
                raise ValueError("Expression did not evaluate to a number")
            
            return float(result)
        
        except ZeroDivisionError:
            raise ValueError("Division by zero is not allowed")
        except ValueError as e:
            raise e
        except Exception as e:
            raise ValueError(f"Invalid expression: {str(e)}")
    
    def calculate(self, expression: str) -> float:
        """
        Calculate result from expression string.
        
        Args:
            expression: Mathematical expression string
            
        Returns:
            Calculated result
        """
        result = self.evaluate_expression(expression)
        self.result = result
        self.current_expression = expression
        return result
