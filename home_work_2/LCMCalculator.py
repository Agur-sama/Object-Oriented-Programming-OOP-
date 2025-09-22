class LCMCalculator:
    @staticmethod
    def gcd(a, b):
        while b != 0:
            a, b = b, a % b
        return a
    
    @staticmethod
    def lcm(a, b):
        return abs(a * b) // LCMCalculator.gcd(a, b)