
store_name = "Kibanda Fresh Mart"   
tax_rate = 0.08            
free_bag_limit = 3                  
is_store_open = True                


store_config = {
    "store_name": store_name,
    "tax_rate": tax_rate,
    "free_bag_limit": free_bag_limit,
    "is_store_open": is_store_open,
}


first_name = input("Enter your first name: ")
item_price = float(input("Enter the item price: $"))
quantity = int(input("Enter the quantity purchased: "))
member_status = input("Are you a loyalty member? (yes/no): ")


subtotal = item_price * quantity
tax_amount = subtotal * tax_rate
total_cost = subtotal + tax_amount

gets_free_bag = quantity >= free_bag_limit
is_member = member_status.strip().lower() == "yes"   
gets_discount = is_member and subtotal >= 20.0

final_total = total_cost - (5.0 * gets_discount)

print("\n" + "=" * 36)
print(f"{store_name:^36}")
print("=" * 36)
print(f"Customer:        {first_name}")
print(f"Subtotal:        ${round(subtotal, 2):.2f}")
print(f"Tax (8%):        ${round(tax_amount, 2):.2f}")
print(f"Final Total:     ${round(final_total, 2):.2f}")
print(f"Free Bag:        {gets_free_bag}")
print(f"Member Discount: {gets_discount}")
print("-" * 36)


cash_tendered = float(input("Enter cash tendered: $"))
is_payment_enough = cash_tendered >= round(final_total, 2)
change_due = cash_tendered - round(final_total, 2)

print(f"Cash Tendered:   ${cash_tendered:.2f}")
print(f"Payment Enough:  {is_payment_enough}")
print(f"Change Due:      ${round(change_due, 2):.2f}")
print("=" * 36)


starting_stock = 50
remaining_stock = starting_stock - quantity
needs_restock = remaining_stock < 10 or remaining_stock == 0
ready_for_next_customer = store_config["is_store_open"] and remaining_stock > 0

print("\n--- Manager Summary ---")
print(f"Remaining Stock:         {remaining_stock}")
print(f"Needs Restock:           {needs_restock}")
print(f"Ready for Next Customer: {ready_for_next_customer}")