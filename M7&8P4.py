# Problem 4 
# Reads item name, quantity, and price from a text file.
# It then computes the extended price for each item and
# displays each record, then outputs the total, order count, and average order.

# Open the file for reading 
f = open("orders.txt", "r")

total_extended = 0.0
order_count = 0

item = str(f.readline().rstrip('\n'))

while item != "": 
    quantity = float(f.readline())
    price = float(f.readline())
    # Calculate extended price for this item
    ep = quantity * price

    # Calculate totals and count
    total_extended = total_extended + ep
    order_count = order_count + 1

    # Display record for current item
    print("Item:", item)
    print("Quantity:", quantity)
    print("Price: $", price)
    print("Extended Price: $", ep)
    print()

    
    item = str(f.readline().rstrip('\n'))

f.close()

# calculate and display summary totals
avg = total_extended / order_count
print("Total Extended Prices: $", total_extended)
print("Number of Orders:", order_count)
print("Average Order: $", avg)
