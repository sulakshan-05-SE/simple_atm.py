def add(num1, num2):
    return num1 / num2

try:
    number1 = int(input('Enter the first number: '))
    number2 = int(input('Enter another number: '))

    answer = add(number1, number2)
    print(answer)

except ZeroDivisionError:
    print('You can\'t divide by 0')
except:
    print('Some errors occurred')

print('Thank you for using our calculator')
