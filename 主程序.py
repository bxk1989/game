##########################    初始化    ##########################


import sys as s
import easygui as eg
import random as r
import time as t
money=3
weed_seed=2
carrot_seed=1
potato_seed=1
tomato_seed=0
answer="none"
seeds_to_buy="none"


##########################    定义函数    ##########################


def buy_seeds(seed):
    global money
    global weed_seed
    global carrot_seed
    global potato_seed
    global tomato_seed
    global answer
    
    if seed == "weed":
        answer=eg.integerbox("Every 10 ones cost you 3 coins.\nHow many do you want to buy?")
        if answer == 0:
            eg.msgbox("Error.")
            s.exit(1)
        elif money < answer/10*3:
            eg.msgbox(f"No enough money!\nNeed {answer/10*3},you have{money}.")
        else:
            money -= answer/10*3
            eg.msgbox(f"Traded successfully!\nIt cost {answer/10*3}.\nYou still have {money}.")
            
    elif seed == "potato":
        answer=eg.integerbox("Every 10 ones cost you 5 coins.\nHow many do you want to buy?")
        if answer == 0:
            eg.msgbox("Error.")
            s.exit(1)
        elif money < answer/10*5:
            eg.msgbox(f"No enough money!\nNeed {answer/10*5},you have{money}.")
        else:
            money -= answer/10*5
            eg.msgbox(f"Traded successfully!\nIt cost {answer/10*5}.\nYou still have {money}.")
            
    elif seed == "carrot":
        answer=eg.integerbox("Every 10 ones cost you 6 coins.\nHow many do you want to buy?")
        if answer == 0:
            eg.msgbox("Error.")
            t.sleep(2)
            s.exit(1)
        elif money < answer/10*6:
            eg.msgbox(f"No enough money!\nNeed {answer/10*6},you have{money}.")
        else:
            money -= answer/10*6
            eg.msgbox(f"Traded successfully!\nIt cost {answer/10*6}.\nYou still have {money}.")
    elif seed == "tomato":
        answer=eg.integerbox("Every 10 ones cost you 8 coins.\nHow many do you want to buy?")
        if answer == 0:
            eg.msgbox("Error.")
            s.exit(1)
        elif money < answer/10*6:
            eg.msgbox(f"No enough money!\nNeed {answer/10*6},you have{money}.")
        else:
            money -= answer/10*6
            eg.msgbox(f"Traded successfully!\nIt cost {answer/10*6}.\nYou still have {money}.")
    else:
        eg.msgbox("The seed is not avilable.\nPlease try again.")
        #后续加重选机制


def choose_seeds():
    global seeds_to_buy
    seeds_to_buy=eg.enterbox("Which kind of seeds do you want to buy,\nweeds seeds, potato seeds, carrot seeds or tomato seeds?",default="e.g. weed")
    if seeds_to_buy == "":
        eg.msgbox("Error,\nPlease enter a kind of seed")
        t.sleep(2)
        s.exit(1)
    else:
        buy_seeds(seeds_to_buy)


##########################    运行    ##########################


choose_seeds()
