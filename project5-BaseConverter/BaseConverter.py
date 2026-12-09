#BaseConverter.py

"""This program takes a number and a base from the user before converting the number to the base specified"""

def base_converter(n, b):
    str_num = ""
    while n > 0:
        r = n % b
        n = n // b
        str_num = str(r) + str_num
        
    return str_num


numb = int(input("What number do you want converted? "))

base = int(input("What base do you want it converted to? "))


if 1 < base < 10:
    converted = base_converter (numb, base)
    print(f"{numb} converted to base {base} is {converted}")

else:
    print("This program only converts to bases 2, 3, 4, 5, 6, 7, 8, and 9.")

