from.import inventory_data

#oh also need it to link to class projects or workorders 
# so when one is pulled it updates quantities


#item name, current quantity, add, delete-----adding in item with starting quantity, define this
#date, item name, remove, quantity, notes ------- for removing inventory, define this
#def main dict to use, user input here (oh do i need it to specify group?)



def choose_category(inventory_categories):
    print("Categories:")
    for key in inventory_categories.keys():
        print ("-",key)
    return input("Choose a category: ")

# Add or update 
def add_update_item ():   
    category = choose_category(inventory_data.inventory_categories)
    item = input ("Item name: ")
    quantity = int(input("Quantity: "))

    if category not in inventory_data.inventory_categories:
        print("Invalid category")
        return
    if item == "":
        print ("Invalid item")
        return
    if quantity < 0:
        print ("Invalid amount")
        return



    inventory_data.inventory_categories[category][item] = inventory_data.inventory_categories[category].get(item, 0) + quantity
    print(f"{item} now has {inventory_data.inventory_categories[category][item]} units.")

#delete item
def delete_item():
    category = choose_category(inventory_data.inventory_categories)
    item = input("Item to delete: ").lower()

    if category not in inventory_data.inventory_categories:
        print("Invalid category.")
        return

    if item in inventory_data.inventory_categories[category]:
        del inventory_data.inventory_categories[category][item]
        print(f"{item} removed from {category}.")
    else:
        print("Item not found.")



#display_menu()
#choose_category()
#add_update_item()
#delete_item()