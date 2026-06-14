import random
print("🪙 Coin Toss Simelator...")
coin=["Heads","Tails"]
n=int(input("Enter how many times you want to toss the coin : "))

heads=0
tails=0
for i in range(n):
    result=random.choice(coin)
    print("Toss :",i+1,result)

    if result=="Heads":
        heads=heads+1
    else:
        tails=tails+1
            
print("\n📊 Result")
print("Total Heads:", heads)
print("Total Tails:", tails)