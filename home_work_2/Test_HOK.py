from LCMCalculator import LCMCalculator

def test_lcm_calculator():
    for i in range(1, 11):
        if i == 1:
            a, b = 1, 1
        else:
            a, b = i, i + 1
        
        result = LCMCalculator.lcm(a, b)
        print(f"НОК({a}, {b}) = {result}")

if __name__ == "__main__":
    test_lcm_calculator()