try:
    num1,num2=eval(input('enter two numbers separated by a comma:'))
    result=num1/num2
    print(result)
except ZeroDivisionError:
    print('division by zero in math is impossible but with God everything is possible')
except TypeError:
    print('write two numbers rather than one because two minds are better than one')
except SyntaxError:
    print('you cannot leave the answer blank because your mind is not blank')
finally:
    print('do not put wrong input because you are never wrong')
