import random,os
import tkinter as tk
from tkinter import simpledialog
import matplotlib.pyplot as plt
from tqdm import tqdm

def trade():
    for trader in traders:
        able_to_buy = False
        able_to_sell = False
        bid = price*random.uniform(0.98,1.02)

        if trader["cash"]/bid > 1:
            able_to_buy = True
            demanded_coins = random.randint(1,int(trader["cash"]/bid))
        elif trader["cash"]/bid == 1:
            able_to_buy = True
            demanded_coins = 1

        if trader["coins"] > 1:
            able_to_sell = True
            if trader["risk"] <= 0.2:
                try:
                    selling_coins = random.randint(1,int(trader["coins"]/4))
                except:
                    selling_coins = 1
            elif 0.2 < trader["risk"] < 0.48:
                try:
                    selling_coins = random.randint(1,int(trader["coins"]/2))
                except:
                    selling_coins = 1
            else:
                selling_coins = random.randint(1,trader["coins"])

        elif trader["coins"] == 1 and random.randint(0,1) == 1:
            able_to_sell = True
            selling_coins = 1
            
        if able_to_sell: 

            high = trader["risk factor"][1]
            low = trader["risk factor"][0]
            ask = price*random.uniform(0.98,1.02)

            if price <= low and trader["risk"] <= 0.35:
                Sellers.append([trader["trader ID"], ask, selling_coins])
                able_to_sell = False
            elif price <= low and trader["risk"] > 0.35 and random.randint(0,2) == 2:
                Sellers.append([trader["trader ID"], ask, selling_coins])
                able_to_sell = False
            elif price >= high and trader["risk"] <= 0.35:
                Sellers.append([trader["trader ID"], ask, selling_coins])
                able_to_sell = False
            elif price >= high and trader["risk"] > 0.35 and random.randint(0,2) == 2:
                Sellers.append([trader["trader ID"], ask, selling_coins])
                able_to_sell = False

            if able_to_sell:
                estimated_price = price*random.uniform(0.98,1.02)
                low  = estimated_price*random.uniform(0.8,0.995)   # 80–95% of price
                high = estimated_price*random.uniform(0.995,1.2)   # 105–120% of price
                trader["risk factor"] = [low,high]

        if able_to_buy:
            if trader["cash"] >= demanded_coins*bid:
                if demanded_coins*bid >= trader["cash"]/2:
                    if trader["risk"] >= 0.48:
                        Buyers.append([trader["trader ID"], bid, demanded_coins])
                        continue
                elif trader["cash"]/5 <= demanded_coins*bid < trader["cash"]/2:
                    if 0.25 <= trader["risk"] < 0.48:
                        Buyers.append([trader["trader ID"], bid, demanded_coins])
                        continue
                else:
                    Buyers.append([trader["trader ID"], bid, demanded_coins])
                       
def launch():
    global on_the_market,price,available_coins,liquidity
    total_cost = 0
    total_coins = 0
    if time_intervals == 0:
        on_the_market = available_coins
    launch_coins = int(on_the_market/8)
    
    while launch_coins > 0 and available_coins > 0:
        estimated_price = price*random.uniform(0.98,1.02)
        indexes = [x for x in range(population)]
        while True:
            if len(indexes) == 0:
                break

            index = random.choice(indexes)
            indexes.remove(index)
            Buyer = traders[index]
            
            if Buyer["cash"]/estimated_price < 1:
                continue
            else:
                break

        if len(indexes) == 0:
            break
        coin_ask = random.randint(1,int(Buyer["cash"]/estimated_price))
        num_coins = min(coin_ask, launch_coins,available_coins)
        
        low  = estimated_price*random.uniform(0.8,0.995)   # 80–95% of price
        high = estimated_price*random.uniform(0.995,1.2)      # 105–120% of price
        Buyer["risk factor"] = [low,high]

        transfered_money = num_coins*estimated_price

        Buyer["coins"] += num_coins
        Buyer["cash"] -= transfered_money

        launch_coins -= num_coins
        available_coins -= num_coins
        liquidity += transfered_money

        total_cost += transfered_money
        total_coins += num_coins

    if total_coins > 0:
        price = total_cost / total_coins
        Mean.append(price)

def market():
    global price
    if not Buyers or not Sellers:
        Buyers.clear(); Sellers.clear()
        return

    buyers_sorted  = sorted(Buyers,  key=lambda b: -b[1])  # highest bid first
    sellers_sorted = sorted(Sellers, key=lambda s:  s[1])  # lowest ask first

    bi = si = 0
    total_cost = total_coins = 0
    clearing_price = price

    while bi < len(buyers_sorted) and si < len(sellers_sorted):
        buyer = buyers_sorted[bi]
        seller = sellers_sorted[si]
        if buyer[0] == seller[0]:               # self-trade guard, same as before
            if random.randint(0,1) == 1: si += 1
            else: bi += 1
            continue
        if buyer[1] < seller[1]:                # no more crossing pairs
            break
        clearing_price = (seller[1]+buyer[1])/2
        fill = min(buyer[2], seller[2])
        Buyer, Seller = traders[buyer[0]], traders[seller[0]]
        low  = clearing_price*random.uniform(0.8,0.995)   # 80–95% of price
        high = clearing_price*random.uniform(0.995,1.2)      # 105–120% of price
        Buyer["risk factor"] = [low,high]
        Buyer["coins"] += fill;  Buyer["cash"]  -= fill*clearing_price
        Seller["coins"] -= fill; Seller["cash"] += fill*clearing_price
        buyer[2] -= fill; seller[2] -= fill
        total_cost += fill*clearing_price; total_coins += fill
        if buyer[2] == 0: bi += 1
        if seller[2] == 0: si += 1

    if total_coins > 0:
        price = total_cost/total_coins
        Mean.append(price)
    Buyers.clear(); Sellers.clear()

def income():
    for trader in traders:
        income = random.uniform(-1,1)
        trader["cash"] += income

#launch info
price = 10.00
coins = 1_000_000
available_coins = 100_000
liquidity = 10_000
n = 100

#traders
traders = []

population = 1_000
cash = 10_000
for trader in range(population):
    risk = random.uniform(0,0.5)
    traders.append({"trader ID": trader, "cash": cash, "coins": 0,
                    "risk": risk, "risk factor": None})

Mean = []                    

Buyers = []
Sellers = []
chart = False

time_intervals = 0
max_interval = 50_000
run = True
with tqdm(total=max_interval) as bar:
    while time_intervals < max_interval and run:
        if available_coins > 0 and time_intervals%50 == 0:
            launch()
            time_intervals += 1
            continue
        trade()
        market()
        income()
        time_intervals += 1
        bar.update(1)

plt.plot([i for i in range(len(Mean))],Mean,color='dimgrey')
plt.title("Price Graph")
plt.xlabel("Time Interval")
plt.ylabel("Average Price")
plt.grid()

root = tk.Tk()
root.withdraw()

#ask for the file name
name = simpledialog.askstring("Save Graph","Enter Graph name:")

#file loc
folder = r"C:\Users\Alireza\PycharmProjects\PythonProject\python-economy simulation\Graphs"

#save
if name:
    filepath = os.path.join(folder, name + ".png")
    plt.savefig(filepath, dpi=300,bbox_inches="tight")
    print(f"Saved as: {filepath}")

plt.show()
