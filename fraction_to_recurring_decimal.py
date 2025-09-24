"""
Given two integers representing the numerator and denominator of a fraction, return the fraction in string format.

If the fractional part is repeating, enclose the repeating part in parentheses.

If multiple answers are possible, return any of them.

It is guaranteed that the length of the answer string is less than 104 for all the given inputs.
"""
def fractionToDecimal(numerator: int, denominator: int) -> str:
    result = numerator/denominator
    result = str(result)
    decimal_value = result.split('.')[-1]
    if len(decimal_value) <= 1:
        return result
    
    divisors = []
    # decimal_len  = len(decimal_value)
    for i in len(decimal_value):
        if len(decimal_value) % i == 0:
            divisors.append(i)

    i = 0
    for n in len(decimal_value):
        if decimal_value[i:n] 
        

    new_decimal_value = decimal_value + decimal_value
    if decimal_value in new_decimal_value:
        return decimal_value
    new_decimal_value.removeprefix()
    print(new_decimal_value)
    
    return result
    # print(str(result))
    

print(fractionToDecimal(numerator = 4, denominator = 333))