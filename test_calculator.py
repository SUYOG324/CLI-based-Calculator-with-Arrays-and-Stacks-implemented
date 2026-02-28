from calculator import Calculator

def test_calculator():
    calc = Calculator()
    
    test_cases = [
        ("3 + 4", 7.0),
        ("10 - 2 * 3", 4.0),
        ("(10 - 2) * 3", 24.0),
        ("2 ^ 3", 8.0),
        ("10 / 2", 5.0),
        ("2 + 3 * 4 ^ 2", 50.0),
        ("(2 + 3) * (4 + 5)", 45.0),
        ("10 + 2 * (3 + 4) / 2", 17.0),
        ("3.5 + 1.5", 5.0),
    ]
    
    print("Running tests...")
    passed = 0
    for expr, expected in test_cases:
        result = calc.calculate(expr)
        if result == expected:
            print(f"PASS: {expr} = {result}")
            passed += 1
        else:
            print(f"FAIL: {expr}, Expected: {expected}, Got: {result}")
            
    print(f"\nPassed {passed}/{len(test_cases)} tests.")

if __name__ == "__main__":
    test_calculator()
