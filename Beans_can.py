"""
Bean can problem
    1 Can -> 2 Types: White bean and Black bean
    White_beans > 0
    Black_beans > 0
    randomly picks 2 beans from the can
    if 2 beans has the same color
        => put 1 black bean back into the can
    if 2 beans has different color
        => put 1 white bean back into the can

    Repeat until finally one bean is left in the can. What is its color ?

total_beans = white_beans + black_beans 
white_beans_rates = white_beans/total_beans * 100
black_beans_rates = black_beans/total_beans * 100
"""

import random

def check_w_or_b_beans_amount(white_beans, black_beans):
    if white_beans == 0 or black_beans == 0: 
        return False
    else:
        return True
    
def beans_can(white_beans, black_beans):
    if check_w_or_b_beans_amount(white_beans, black_beans) == False:
        return 'Invalid'
    
    beans = ['white', 'black']
    total_beans = white_beans + black_beans

    while total_beans > 1:
        beans_rate = [white_beans/total_beans * 100, black_beans/total_beans * 100]

        picks_1 = random.choices(beans, weights=beans_rate, k=1)

        if picks_1[0] == 'white':
            white_beans -= 1
        else:
            black_beans -= 1

        beans_rate = [white_beans/total_beans * 100, black_beans/total_beans * 100]

        picks_2 = random.choices(beans, weights=beans_rate, k=1)

        if picks_2[0] == 'white':
            white_beans -= 1
        else:
            black_beans -= 1

        if picks_1[0] == picks_2[0]:
            black_beans += 1
        else:
            white_beans += 1

        total_beans = white_beans + black_beans
        
    print("")
    if white_beans > black_beans:
        return 'white'
    else:
        return 'black'
        
result = beans_can(31,3)
print(result)

# if white beans amount is odd => last bean is white
# if white beans amount is even => last bean is black