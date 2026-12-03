import math

class AreaCalc:
    # TODO: Implement calculate method
    def calculate(self, lenght, width = None): 
        if not width: 
            area = ((lenght)**2) * math.pi
            return round(area, 2)
        else: 
            area = lenght * width
            return area
    

    
# Don't modify the following code
calc = AreaCalc()
print(calc.calculate(5))    
print(calc.calculate(4, 6))
