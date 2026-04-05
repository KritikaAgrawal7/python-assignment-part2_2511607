# Python Assignment Part 2 - Restaurant Menu & Order Management System

# ----------------------------------------
# PROVIDED DATA
# ----------------------------------------

menu = {
    "Paneer Tikka": {"category": "Starters", "price": 180.0, "available": True},
    "Chicken Wings": {"category": "Starters", "price": 220.0, "available": False},
    "Veg Soup": {"category": "Starters", "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains", "price": 320.0, "available": True},
    "Dal Tadka": {"category": "Mains", "price": 180.0, "available": True},
    "Veg Biryani": {"category": "Mains", "price": 250.0, "available": True},
    "Garlic Naan": {"category": "Mains", "price": 40.0, "available": True},
    "Gulab Jamun": {"category": "Desserts", "price": 90.0, "available": True},
    "Rasgulla": {"category": "Desserts", "price": 80.0, "available": True},
    "Ice Cream": {"category": "Desserts", "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka": {"stock": 10, "reorder_level": 3},
    "Chicken Wings": {"stock": 8, "reorder_level": 2},
    "Veg Soup": {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka": {"stock": 20, "reorder_level": 5},
    "Veg Biryani": {"stock": 6, "reorder_level": 3},
    "Garlic Naan": {"stock": 30, "reorder_level": 10},
    "Gulab Jamun": {"stock": 5, "reorder_level": 2},
    "Rasgulla": {"stock": 4, "reorder_level": 3},
    "Ice Cream": {"stock": 7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1, "items": ["Paneer Tikka", "Garlic Naan"], "total": 220.0},
        {"order_id": 2, "items": ["Gulab Jamun", "Veg Soup"], "total": 210.0},
        {"order_id": 3, "items": ["Butter Chicken", "Garlic Naan"], "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4, "items": ["Dal Tadka", "Garlic Naan"], "total": 220.0},
        {"order_id": 5, "items": ["Veg Biryani", "Gulab Jamun"], "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0},
        {"order_id": 7, "items": ["Butter Chicken", "Veg Biryani"], "total": 570.0},
        {"order_id": 8, "items": ["Garlic Naan", "Gulab Jamun"], "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9, "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"], "total": 270.0},
    ]
}

# ----------------------------------------
# TASK 1: EXPLORE THE MENU
# ----------------------------------------

print("=== TASK 1: EXPLORE THE MENU ===\n")

# List of categories to print menu in grouped format
categories = ["Starters", "Mains", "Desserts"]

# Loop through each category first
for category in categories:
    print(f"===== {category} =====")

    # Now loop through all menu items and print only those matching the current category
    for item_name, details in menu.items():
        if details["category"] == category:
            price = details["price"]

            # Convert True/False availability into readable label
            if details["available"]:
                status = "[Available]"
            else:
                status = "[Unavailable]"

            # Print formatted menu line
            print(f"{item_name:<20} ₹{price:.2f}   {status}")

    print()

# ----------------------------------------
# STATS
# ----------------------------------------

# Total number of items in menu
total_items = len(menu)

# Count how many items are available
available_count = 0

# Track the most expensive item
most_expensive_item = ""
highest_price = 0

# Store items priced under 150
items_under_150 = []

# Loop through menu to calculate stats
for item_name, details in menu.items():
    price = details["price"]

    # Count available items
    if details["available"]:
        available_count += 1

    # Find most expensive item
    if price > highest_price:
        highest_price = price
        most_expensive_item = item_name

    # Collect items priced under 150
    if price < 150:
        items_under_150.append((item_name, price))

# Print results
print("Menu Summary:")
print(f"Total number of items: {total_items}")
print(f"Total available items: {available_count}")
print(f"Most expensive item: {most_expensive_item} - ₹{highest_price:.2f}")

print("\nItems priced under ₹150:")
for item, price in items_under_150:
    print(f"- {item} - ₹{price:.2f}")

print()

# ----------------------------------------
# TASK 2: CART OPERATIONS
# ----------------------------------------

print("=== TASK 2: CART OPERATIONS ===\n")

# Cart starts empty
cart = []


# Function to print current cart state
def print_cart(cart):
    print("Current Cart:")
    if len(cart) == 0:
        print("Cart is empty.")
    else:
        for item in cart:
            print(item)
    print()


# Function to add item to cart
def add_to_cart(item_name, quantity):
    # Check if item exists in menu
    if item_name not in menu:
        print(f"Cannot add '{item_name}' - item does not exist in menu.\n")
        return

    # Check if item is available
    if not menu[item_name]["available"]:
        print(f"Cannot add '{item_name}' - item is currently unavailable.\n")
        return

    # Check if item already exists in cart
    for item in cart:
        if item["item"] == item_name:
            item["quantity"] += quantity
            print(f"Updated '{item_name}' quantity to {item['quantity']}.\n")
            return

    # If item not already in cart, add as new entry
    cart.append({
        "item": item_name,
        "quantity": quantity,
        "price": menu[item_name]["price"]
    })

    print(f"Added '{item_name}' x {quantity} to cart.\n")


# Function to remove item from cart
def remove_from_cart(item_name):
    for item in cart:
        if item["item"] == item_name:
            cart.remove(item)
            print(f"Removed '{item_name}' from cart.\n")
            return

    print(f"Cannot remove '{item_name}' - item not found in cart.\n")


# Function to update quantity of an item already in cart
def update_quantity(item_name, new_quantity):
    for item in cart:
        if item["item"] == item_name:
            item["quantity"] = new_quantity
            print(f"Updated '{item_name}' quantity to {new_quantity}.\n")
            return

    print(f"Cannot update '{item_name}' - item not found in cart.\n")


# Function to print final order summary
def print_order_summary():
    print("========== ORDER SUMMARY ==========")

    subtotal = 0

    for item in cart:
        item_name = item["item"]
        quantity = item["quantity"]
        price = item["price"]
        line_total = quantity * price
        subtotal += line_total

        print(f"{item_name:<20} x{quantity:<3} ₹{line_total:.2f}")

    print("-----------------------------------")
    print(f"Subtotal:              ₹{subtotal:.2f}")

    gst = subtotal * 0.05
    print(f"GST (5%):              ₹{gst:.2f}")

    total_payable = subtotal + gst
    print(f"Total Payable:         ₹{total_payable:.2f}")
    print("===================================\n")



# ----------------------------------------
# SIMULATION STEPS
# ----------------------------------------

# Step 1: Add Paneer Tikka x 2
add_to_cart("Paneer Tikka", 2)
print_cart(cart)

# Step 2: Add Gulab Jamun x 1
add_to_cart("Gulab Jamun", 1)
print_cart(cart)

# Step 3: Add Paneer Tikka x 1 (should update quantity to 3)
add_to_cart("Paneer Tikka", 1)
print_cart(cart)

# Step 4: Try to add Mystery Burger (does not exist)
add_to_cart("Mystery Burger", 1)
print_cart(cart)

# Step 5: Try to add Chicken Wings (unavailable)
add_to_cart("Chicken Wings", 1)
print_cart(cart)

# Step 6: Remove Gulab Jamun
remove_from_cart("Gulab Jamun")
print_cart(cart)

# Final Order Summary
print_order_summary()

# ----------------------------------------
# TASK 3: INVENTORY TRACKER WITH DEEP COPY
# ----------------------------------------

print("=== TASK 3: INVENTORY TRACKER WITH DEEP COPY ===\n")

import copy

# Create a deep copy of inventory before making any changes
inventory_backup = copy.deepcopy(inventory)

# ----------------------------------------
# STEP 1: PROVED DEEP COPY WORKS
# ----------------------------------------

print("Before manual stock change:")
print("Original Paneer Tikka stock:", inventory["Paneer Tikka"]["stock"])
print("Backup Paneer Tikka stock:  ", inventory_backup["Paneer Tikka"]["stock"])
print()

# Manually change stock in original inventory
inventory["Paneer Tikka"]["stock"] = 5

print("After manual stock change in original inventory:")
print("Original Paneer Tikka stock:", inventory["Paneer Tikka"]["stock"])
print("Backup Paneer Tikka stock:  ", inventory_backup["Paneer Tikka"]["stock"])
print()

# Restore inventory to original state before continuing actual task
inventory = copy.deepcopy(inventory_backup)

print("Inventory restored before order fulfillment.")
print("Restored Paneer Tikka stock:", inventory["Paneer Tikka"]["stock"])
print()


# ----------------------------------------
# STEP 2: DEDUCT FINAL CART ITEMS FROM INVENTORY
# ----------------------------------------

print("Deducting final cart items from inventory...\n")

for cart_item in cart:
    item_name = cart_item["item"]
    quantity_needed = cart_item["quantity"]

    # Check if item exists in inventory
    if item_name in inventory:
        current_stock = inventory[item_name]["stock"]

        # If enough stock is available, deduct full quantity
        if current_stock >= quantity_needed:
            inventory[item_name]["stock"] -= quantity_needed
            print(f"{item_name}: Deducted {quantity_needed} units. Remaining stock = {inventory[item_name]['stock']}")

        # If stock is insufficient, deduct only available stock
        else:
            print(f"Warning: {item_name} has insufficient stock.")
            print(f"Only {current_stock} unit(s) available. Deducting available stock only.")
            inventory[item_name]["stock"] = 0

print()


# ----------------------------------------
# STEP 3: PRINT REORDER ALERTS
# ----------------------------------------

print("Reorder Alerts:")

reorder_found = False

for item_name, details in inventory.items():
    stock = details["stock"]
    reorder_level = details["reorder_level"]

    if stock <= reorder_level:
        print(f"⚠ Reorder Alert: {item_name} - Only {stock} unit(s) left (reorder level: {reorder_level})")
        reorder_found = True

if not reorder_found:
    print("No reorder alerts at the moment.")

print()


# ----------------------------------------
# STEP 4: PRINT INVENTORY VS BACKUP
# ----------------------------------------

print("Final Inventory:")
for item_name, details in inventory.items():
    print(f"{item_name}: {details}")

print("\nInventory Backup (Original Copy):")
for item_name, details in inventory_backup.items():
    print(f"{item_name}: {details}")

print()

# ----------------------------------------
# TASK 4: DAILY SALES LOG ANALYSIS
# ----------------------------------------

print("=== TASK 4: DAILY SALES LOG ANALYSIS ===\n")

# ----------------------------------------
# STEP 1: PRINT TOTAL REVENUE PER DAY
# ----------------------------------------

print("Total Revenue Per Day:")

daily_revenue = {}

for date, orders in sales_log.items():
    total_revenue = 0

    # Add total of each order for that date
    for order in orders:
        total_revenue += order["total"]

    daily_revenue[date] = total_revenue
    print(f"{date} → ₹{total_revenue:.2f}")

print()


# ----------------------------------------
# STEP 2: FIND BEST-SELLING DAY
# ----------------------------------------

best_day = max(daily_revenue, key=daily_revenue.get)

print(f"Best-Selling Day: {best_day} with revenue ₹{daily_revenue[best_day]:.2f}")
print()


# ----------------------------------------
# STEP 3: FIND MOST ORDERED ITEM
# ----------------------------------------

item_count = {}

for date, orders in sales_log.items():
    for order in orders:
        for item in order["items"]:
            if item in item_count:
                item_count[item] += 1
            else:
                item_count[item] = 1

most_ordered_item = max(item_count, key=item_count.get)

print(f"Most Ordered Item: {most_ordered_item} ({item_count[most_ordered_item]} times)")
print()


# ----------------------------------------
# STEP 4: ADD NEW DAY TO SALES LOG
# ----------------------------------------

sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0}
]

print("Updated Revenue Per Day After Adding 2025-01-05:")

updated_daily_revenue = {}

for date, orders in sales_log.items():
    total_revenue = 0

    for order in orders:
        total_revenue += order["total"]

    updated_daily_revenue[date] = total_revenue
    print(f"{date} → ₹{total_revenue:.2f}")

print()

updated_best_day = max(updated_daily_revenue, key=updated_daily_revenue.get)
print(f"Updated Best-Selling Day: {updated_best_day} with revenue ₹{updated_daily_revenue[updated_best_day]:.2f}")
print()


# ----------------------------------------
# STEP 5: PRINT NUMBERED LIST OF ALL ORDERS
# ----------------------------------------

print("Numbered List of All Orders:")

all_orders = []

# Flatten all orders into one list with date included
for date, orders in sales_log.items():
    for order in orders:
        all_orders.append((date, order))

# Use enumerate to print numbered list
for index, (date, order) in enumerate(all_orders, start=1):
    items_joined = ", ".join(order["items"])
    print(f"{index}. [{date}] Order #{order['order_id']} – ₹{order['total']:.2f} – Items: {items_joined}")

print()