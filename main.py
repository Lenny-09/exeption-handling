try:
    number=int(input('enter a number:'))
    print('the number entered is ',number)
except ValueError as ex:
    print('please enter a number instead of a text or letter')