import random

#avg of 3 rolls is 10.5

def traderDecision():
    tval = random.randint(1,2)
    if tval == 1:
        return "buy"
    else:
        return "sell"

def play_round(bid, ask):
    # 1. roll the three dice to get mvalue
    mvalue = random.randint(1,6) + random.randint(1,6) + random.randint(1,6)

    # 2. get the trader's decision
    tdecision = traderDecision()

    # 3. return the bot's profit
    # trader buys at the ask -> bot sold at ask, profits if mvalue is below it
    if tdecision == "buy":
        return ask - mvalue
    # trader sells at the bid -> bot bought at bid, profits if mvalue is above it
    else:
        return mvalue - bid

total = 0
for i in range(10000):
    total += play_round(10, 11)

print(total / 10000)
#trader gains around +0.50 in 10k rounds. favors trader