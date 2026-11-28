# Pocket Money Expense Tracker - Made by Sanjana Vishwakarma

print("--- Sanjana's Pocket Money Tracker ---")

total_money = int(input("Is mahine kitne paise mile? "))
print("Ab kharcha likhte jao, band karne ke liye 'done' likhna")

total_spent = 0
kharcha_list = []

while True:
    item = input("Kis cheez pe kharcha hua? (band karne ke liye 'done'): ")
    if item.lower() == "done":
        break
    price = int(input(f"{item} pe kitne lage? "))
    total_spent += price
    kharcha_list.append(f"{item} - {price} Rs")

bache = total_money - total_spent

print("\n--- Is Mahine ka Hisaab ---")
for k in kharcha_list:
    print(k)

print(f"\nTotal Mila: {total_money} Rs")
print(f"Total Kharcha: {total_spent} Rs")
print(f"Bacha Hua: {bache} Rs")

if bache > 0:
    print("Shabash! Bachat ho gayi 💰")
else:
    print("Is baar thoda zyada kharcha ho gaya, next month sambhal lenge!")
