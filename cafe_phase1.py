"""
Campus Café — Phase 1: Menu Board & Receipt Basics
Python Crash Course, Chapters 1–4

Your name: Josue Rosas 
Date: 12-1-26

Complete each TODO in order. Run the file after every step!
"""
CAFE_NAME = ' campus cafe '
TAX_RATE = 0.0925
MAX_DAILY = 1_000
cafe_name = CAFE_NAME.strip()

print(f'Welcome to {cafe_name}!')
print(f"Today's tax rate is {TAX_RATE:.2%}")
print(f"We can server up to {MAX_DAILY} orders a day.")
hours = 12
open_hour , close_hour = '7:00', '19:00'
print(f"Open {open_hour} to {close_hour} ({hours} hours) ")

raw_code = 'item-latte'
new_code = raw_code.removeprefix('item-')
print(f"Register code '{raw_code}' -> '{new_code}'" )
menu_items = ["latte", "drip coffee", "bagel", "muffin", "chai tea"]
menu_prices = [4.75, 2.50, 3.25, 3.00, 4.25]
print(f"First item: {menu_items[0].title()}")
print(f"Last item:  {menu_items[4].title()}")
menu_items.append("iced tea")
menu_prices.append(3.50)
menu_items.insert(0, 'espresso')
menu_prices.insert(0,3.00)
print(f"Discontinued: {menu_items.pop(6).title()} (${menu_prices.pop(6):.2f})")

i = menu_items.index('muffin')
menu_items.remove(menu_items[i])
del menu_prices[4]
print(f"Menu now has {len(menu_items)} items.")

print(sorted(menu_items))
print(menu_items)
print(len(menu_items))

for i in range(len(menu_items)):
    print(f"{i + 1}. {menu_items[i].title()} ${menu_prices[i]:>5.2f}")
average = sum(menu_prices) / len(menu_prices)
print(f"Cheapest item price: ${min(menu_prices):.2f}")
print(f"Priciest item price: ${max(menu_prices):.2f}")
print(f"Average price:       ${(average):.2f} ")

with_tax = [round(p * (1 + TAX_RATE), 2) for p in menu_prices]
print(f"Prices with Tax: {with_tax}")
top_picks = menu_items[0:3]
top_picks = [item.title() for item in top_picks]
print(f"Today's top picks: {top_picks}")


subtotal = 0
order = ["latte", "bagel", "latte"]
print()
print(f"----- RECEIPT -----")
for item in order:
    subtotal += menu_prices[menu_items.index(item)]
for item in order: 
    price = menu_prices[menu_items.index(item)]
    print(f"{item.title():<15} ${price:>5.2f}")
print('-----------------------')
tax = round(subtotal * TAX_RATE,2) 
total = subtotal + tax
print(f"Subtotal        ${subtotal}")
print(f"Tax             ${tax} ")
print(f"Total           ${total}     ")



