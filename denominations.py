


denominations = [1000, 500, 100, 50, 20, 10, 5, 2, 1]

amount = int(input("Enter the amount: "))


for denom in denominations:
    print("--------------------------")
    print("current amount:", amount)
    print("denomination:", denom)
    count = amount // denom
    print("count:", count)
    print(denom, "x", count)
    amount = amount % denom
    print("--------------------------")
