import re

class Stack:
    """A simple stack implementation using a list (array)."""
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self.is_empty():
            return self._items.pop()
        raise IndexError("pop from empty stack")

    def peek(self):
        if not self.is_empty():
            return self._items[-1]
        return None

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

class Calculator:
    def __init__(self):
        self.operators = {
            '+': (1, 'L'),
            '-': (1, 'L'),
            '*': (2, 'L'),
            '/': (2, 'L'),
            '^': (3, 'R')
        }

    def tokenize(self, expression):
        # Improved regex to handle multi-digit numbers and decimals
        pattern = r'\d+\.?\d*|[+\-*/^()]'
        return re.findall(pattern, expression)

    def shunting_yard(self, tokens):
        """Converts infix expression to postfix (Reverse Polish Notation) using Shunting-yard algorithm."""
        output_queue = []
        operator_stack = Stack()

        for token in tokens:
            if re.match(r'\d+\.?\d*', token):
                output_queue.append(token)
            elif token in self.operators:
                while (not operator_stack.is_empty() and 
                       operator_stack.peek() != '(' and
                       (self.operators[operator_stack.peek()][0] > self.operators[token][0] or
                        (self.operators[operator_stack.peek()][0] == self.operators[token][0] and self.operators[token][1] == 'L'))):
                    output_queue.append(operator_stack.pop())
                operator_stack.push(token)
            elif token == '(':
                operator_stack.push(token)
            elif token == ')':
                while not operator_stack.is_empty() and operator_stack.peek() != '(':
                    output_queue.append(operator_stack.pop())
                if operator_stack.is_empty():
                    raise ValueError("Mismatched parentheses")
                operator_stack.pop() # Remove '('

        while not operator_stack.is_empty():
            if operator_stack.peek() == '(':
                raise ValueError("Mismatched parentheses")
            output_queue.append(operator_stack.pop())

        return output_queue

    def evaluate_postfix(self, postfix_tokens):
        """Evaluates a postfix expression using a stack."""
        eval_stack = Stack()

        for token in postfix_tokens:
            if re.match(r'\d+\.?\d*', token):
                eval_stack.push(float(token))
            elif token in self.operators:
                if eval_stack.size() < 2:
                    raise ValueError("Invalid expression")
                b = eval_stack.pop()
                a = eval_stack.pop()
                
                if token == '+': eval_stack.push(a + b)
                elif token == '-': eval_stack.push(a - b)
                elif token == '*': eval_stack.push(a * b)
                elif token == '/':
                    if b == 0: raise ZeroDivisionError("Division by zero")
                    eval_stack.push(a / b)
                elif token == '^': eval_stack.push(a ** b)

        if eval_stack.size() != 1:
            raise ValueError("Invalid expression")
            
        return eval_stack.pop()

    def calculate(self, expression):
        try:
            tokens = self.tokenize(expression)
            postfix = self.shunting_yard(tokens)
            result = self.evaluate_postfix(postfix)
            return result
        except Exception as e:
            return f"Error: {e}"

def main():
    calc = Calculator()
    print("CLI Calculator (Arrays & Stacks)")
    print("Type 'exit' to quit.")
    
    while True:
        try:
            user_input = input("calc > ").strip()
            if user_input.lower() == 'exit':
                break
            if not user_input:
                continue
            
            result = calc.calculate(user_input)
            print(f"Result: {result}")
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
