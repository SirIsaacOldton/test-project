import random,pygame,ctypes
from collections import deque
"""
Here is the code, still has a problem. What I see by changing the exchange price or just using
you're market function was a huge incline leading to a huge downfall and then it stay a bit, th-
en a downfall and so on. Take a look at it yourself
"""
def dark_title_bar(hwnd):

    dwmapi = ctypes.windll.dwmapi

    attribute = 20 
    value = ctypes.c_int(1)

    result = dwmapi.DwmSetWindowAttribute(
        hwnd,
        attribute,
        ctypes.byref(value),
        ctypes.sizeof(value)
    )

pygame.init()

#market screen
W1 = 1350
H1 = 700
market_screen = pygame.display.set_mode((W1, H1))
pygame.display.set_caption("Market")
pygame_hwnd = pygame.display.get_wm_info()["window"]
dark_title_bar(pygame_hwnd)

#FPS
clock = pygame.time.Clock()

colors = {"white":(255,255,255), "black":(0,0,0), "gray":(125,125,125), "red":(255,0,0),
           "green":(0,255,0), "blue":(0,0,255),"yellow":(255,255,0), "purple": (170,0,170)}


def trade():
    for trader in traders:
        able_to_buy = False
        able_to_sell = False
        bid = price*(1+(random.randint(-n,n)/5000))

        if trader["cash"]/bid > 1:
            able_to_buy = True
            demanded_coins = random.randint(1,int(trader["cash"]/bid))
        elif trader["cash"]/bid == 1:
            able_to_buy = True
            demanded_coins = 1

        if trader["coins"] > 1:
            able_to_sell = True
            selling_coins = random.randint(1,trader["coins"])
        elif trader["coins"] == 1:
            able_to_sell = True
            selling_coins = 1
            
        if able_to_sell: 
            high = trader["risk factor"][1]
            low = trader["risk factor"][0]
            ask =  price*(1+(random.randint(-n,n)/5000))
            if price <= low or random.randint(0,100) < 1:
                Sellers.append([trader["trader ID"], ask, selling_coins])
            elif price >= high:
                if trader["risk"] >= 0.25:
                    if random.randint(0,1) == 1:
                        Sellers.append([trader["trader ID"], ask, selling_coins])
                else:
                    Sellers.append([trader["trader ID"], ask, selling_coins])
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
    global price,available_coins,liquidity,on_the_market
    total_cost = 0
    total_coins = 0
    if time_intervals == 0:
        on_the_market = available_coins
    launch_coins = int(on_the_market/1)
    
    while launch_coins > 0:
        estimated_price = price*(1+(random.randint(-n,n)/5000))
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
        
        low  = estimated_price*(1 + random.randint(-200,-5)/1000)   # 80–95% of price
        high = estimated_price*(1 + random.randint(5,200)/1000)      # 105–120% of price
        Buyer["risk factor"] = [low,high]

        Buyer["coins"] += num_coins
        Buyer["cash"] -= num_coins*estimated_price

        launch_coins -= num_coins
        available_coins -= num_coins
        liquidity += num_coins*estimated_price

        total_cost += num_coins*estimated_price
        total_coins += num_coins

    if total_coins > 0:
        price = total_cost / total_coins
        Mean.append(price)
"""    
def market():
    global price,time_intervals
    
    total_cost = 0
    total_coins = 0
    exchange_price = price

    while len(Buyers) > 0 and len(Sellers) > 0:
        seller_index = min(range(len(Sellers)), key = lambda i: Sellers[i][1])
        buyer_index = max(range(len(Buyers)), key = lambda i: Buyers[i][1])

        best_buyer,best_bid,buyer_coins = Buyers[buyer_index]
        best_seller,best_ask,seller_coins = Sellers[seller_index]

        Buyer = traders[best_buyer]
        Seller = traders[best_seller]

        if best_seller == best_buyer:
            chance = random.randint(0,1)
            if chance == 1:
                Sellers.pop(seller_index)
            else:
                Buyers.pop(buyer_index)
            continue

        if best_bid >= best_ask:
            exchange_price = best_ask
            exchange_rate.append(exchange_price)

            low  = price*(1 + random.randint(-20,-5)/100)   # 80–95% of price
            high = price*(1 + random.randint(5,20)/100)      # 105–120% of price
            Buyer["risk factor"] = [low,high]
            if buyer_coins >= seller_coins:
                Buyer["coins"] += seller_coins
                Buyer["cash"] -= seller_coins*exchange_price
                Seller["coins"] -= seller_coins
                Seller["cash"] += seller_coins*exchange_price
                Buyers[buyer_index][2] -= seller_coins
                total_coins += seller_coins
                total_cost += seller_coins*exchange_price
                Sellers.pop(seller_index)
                if buyer_coins == seller_coins:
                    Buyers.pop(buyer_index)   
                continue
            else:
                Buyer["coins"] += buyer_coins
                Buyer["cash"] -= buyer_coins*exchange_price
                Seller["coins"] -= buyer_coins
                Seller["cash"] += buyer_coins*exchange_price
                Sellers[seller_index][2] -= buyer_coins
                total_coins += buyer_coins
                total_cost += buyer_coins*exchange_price
                Buyers.pop(buyer_index)
        else:
            break
    if total_coins > 0:
        price = total_cost/total_coins
        Mean.append(price)
    Buyers.clear()
    Sellers.clear()
"""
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
        clearing_price = (buyer[1] + seller[1]) / 2             # this pair's local midpoint
        exchange_rate.append(clearing_price)
        fill = min(buyer[2], seller[2])
        Buyer, Seller = traders[buyer[0]], traders[seller[0]]
        low  = price*(1 + random.randint(-20,-5)/100)   # 80–95% of price
        high = price*(1 + random.randint(5,20)/100)      # 105–120% of price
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
        income = random.randint(1,10**4)/10**4
        trader["cash"] += income

def game_handling():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
    return True

def market_display():
    global price_update,wealthiest,poorest,top_wealth,chart
    global bottom_wealth,last_update_price,last_update_time
    
    display_x = 0
    display_y = 0
    display_w = W1
    display_h = H1

    graph_x = 5
    graph_y = 5
    graph_w = int(W1*0.55)-5
    graph_h = H1-5

    # Graph background
    market_screen.fill((0,0,0))

    pygame.draw.line(
            market_screen,
            colors["gray"],
            (graph_w+8, display_y),
            (graph_w+8, display_h),
            5
        )

    pygame.draw.line(
                market_screen,
                colors["gray"],
                (graph_w+8, 270),
                (display_w, 270),
                5
            )
        
    pygame.draw.line(
                market_screen,
                colors["gray"],
                (display_x, display_y),
                (display_w, display_y),
                5
            )
    pygame.draw.line(
                market_screen,
                colors["gray"],
                (display_x, display_y),
                (display_x, display_h),
                5
            )
    pygame.draw.line(
                market_screen,
                colors["gray"],
                (display_w, display_y),
                (display_w, display_h),
                5
            )
    pygame.draw.line(
                market_screen,
                colors["gray"],
                (display_x, display_h),
                (display_w, display_h),
                5
            )
    
    lines = 7
    W_divided = int(graph_w/lines)
    H_divided = int(graph_h/lines)
    grid_color = (80,80,80)
    for vertical_grid in range(1,lines):
        pygame.draw.line(market_screen,
                         grid_color,
                         ((vertical_grid*W_divided),graph_y-8),
                         ((vertical_grid*W_divided),graph_h+8))

    for horizontal_grid in range(1,lines):
        pygame.draw.line(market_screen,
                        grid_color,
                        (graph_x+5,(horizontal_grid*H_divided)),
                        (graph_w+5,(horizontal_grid*H_divided)))
        
    lines_2 = 7
    W_divided_2 = int((display_w-graph_w)/lines_2)
    H_divided_2 = int((display_h-270)/lines_2)
    for vertical_grid in range(1,lines_2):
        pygame.draw.line(market_screen,
                            grid_color,
                            ((vertical_grid*W_divided_2)+graph_w+8,275),
                            ((vertical_grid*W_divided_2)+graph_w+8,graph_h+8))
    for horizontal_grid in range(1,lines_2):
        pygame.draw.line(market_screen,
                        grid_color,
                        (graph_w+13,(horizontal_grid*H_divided_2)+270),
                        (display_w,(horizontal_grid*H_divided_2)+270))
        
    if len(Mean) < 2:
        pygame.display.flip()
        clock.tick(60)
        return

    max_price = max(Mean)
    min_price = min(Mean)
    if max_price == min_price:
        max_price += 1

    points = []

    for i, value in enumerate(Mean):
        x = graph_x + (i / (len(Mean) - 1)) * graph_w
        y = graph_y+graph_h-((value-min_price)/(max_price-min_price))*graph_h
        points.append((int(x), int(y)))

    for i in range(1,len(points)):
        if Mean[i] > Mean[i-1]:
            line_color = colors["green"]
        elif Mean[i] < Mean[i-1]:
            line_color = colors["red"]
        else:
            line_color = colors["gray"]
        pygame.draw.line(
            market_screen,
            line_color,
            points[i-1],
            points[i],
            2
        )


    if len(exchange_rate) < 2:
        pygame.display.flip()
        clock.tick(60)
        return

    max_price = max(exchange_rate)
    min_price = min(exchange_rate)
    if max_price == min_price:
        max_price += 1

    points = []
    for i, value in enumerate(exchange_rate):
        x = (graph_w+13) + (i / (len(exchange_rate) - 1)) * (display_w-graph_w-18)
        y = (display_h-270)-((value-min_price)/(max_price-min_price))*(display_h-275)
        y += 268
        points.append((int(x), int(y)))

    for i in range(1,len(points)):
        if exchange_rate[i] > exchange_rate[i-1]:
            line_color = colors["green"]
        elif exchange_rate[i] < exchange_rate[i-1]:
            line_color = colors["red"]
        else:
            line_color = colors["gray"]
        pygame.draw.line(
            market_screen,
            line_color,
            points[i-1],
            points[i],
            2
        )
        
    font = pygame.font.SysFont("couriernew", 20)
    font2 = pygame.font.SysFont("couriernew", 13)
    if time_intervals%100 == 0 or time_intervals < 10:
        if not chart:
            chart = True
        ranked = sorted(
                    traders,
                    key=lambda trader:
                        trader["cash"] + trader["coins"] * price,
                    reverse=True
                )
        last_update_price = price
        wealthiest = ranked[:5]
        top_wealth = []
        for trader in wealthiest:
            top_wealth.append(trader["cash"]+ trader["coins"] * last_update_price)
        poorest = ranked[-5:]
        bottom_wealth = []
        for trader in poorest:
            bottom_wealth.append(trader["cash"]+ trader["coins"] * last_update_price)
        bottom_wealth.reverse()
        last_update_time = time_intervals
    if chart:
        for position, trader in enumerate(wealthiest, 1):
            text1 = f"""{position}. Trader {trader['trader ID']:<5} ${top_wealth[position-1]:,.2f}"""
            stat1 = font2.render(text1,True,colors["white"])
            market_screen.blit(stat1, (780, 50+(20*int(position))))
        
        for position, trader in enumerate(reversed(poorest), 1):
                text2 = f"""{position}. Trader {trader['trader ID']:<5} ${bottom_wealth[position-1]:,.2f}"""
                stat2 = font2.render(text2,True,colors["white"])
                market_screen.blit(stat2, (1080, 50+(20*int(position))))

        title1 = font.render("TOP 5 WEALTHIEST",True,colors["white"])
        title2 = font.render("TOP 5 POOREST",True,colors["white"])
        title3 = font.render(f"Price: ${last_update_price:,.2f}",True,colors["white"])
        title4 = font.render(f"Time Interval: {last_update_time}",True,colors["white"])
        
        market_screen.blit(title1,(800,20))
        market_screen.blit(title2,(1100,20))
        market_screen.blit(title3,(960,180))
        market_screen.blit(title4,(960,200))
    title6 = font.render(f"The Average Price",True,colors["white"])
    title7 = font.render(f"The ExchangeRate",True,colors["white"])
    market_screen.blit(title6,(5,10))
    market_screen.blit(title7,(graph_w+13,280))
    pygame.display.flip()
    clock.tick(60)

#launch info
price = 10.00
coins = 1000000
available_coins = 100000
liquidity = 10000
n = 100

#traders
traders = []

population = 1000
cash = 10000
for trader in range(population):
    risk = random.randint(0,50)/100
    traders.append({"trader ID": trader, "cash": cash, "coins": 0,
                    "risk": risk, "risk factor": None})

Mean = deque(maxlen=1000)                    

Buyers = []
Sellers = []
exchange_rate = deque(maxlen=1000)
chart = False

time_intervals = 0

run = True

while time_intervals < 50000 and run:
    if available_coins > 0 and time_intervals%50 == 0:
        launch()
        market_display()
        time_intervals += 1
        continue
    trade()
    market()

    if run:
        run = game_handling()
        market_display()
        if not run:
            pygame.quit()
    income()
    time_intervals += 1

print(f"""
Market Closed
Liquidity: ${liquidity:,.2f}
Final Price: ${price:,.2f}
""")


