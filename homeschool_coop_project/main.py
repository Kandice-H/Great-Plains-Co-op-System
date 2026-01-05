#main
from Inventory import inventory_logic, inventory_data, inventory_updates




def choose_category(inventory_categories):
    print("Categories:")
    for key in inventory_categories.keys():
        print ("-",key)
    return input("Choose a category: ")

def view_full_inventory():
    all_inv = inventory_logic.get_all_inventory_lists()

    print("\nFull Inventory:")
    for category, items in all_inv.items():
        print(f"\n{category.capitalize()}:")
    for item, qty in items.items():
        print(f" - {item}: {qty}")

def view_category_inventory(): 
    category = choose_category(inventory_data.inventory_categories) 
    items = inventory_logic.get_inventory_list(category) 

    if items is not None: 
        print(f"\nInventory for {category.capitalize()}:") 
        for item, qty in items.items(): 
            print(f" - {item}: {qty}")




#display menu: print inventory manager, add/upadate, delete, view list,exit
def main_menu():
    while True:
        print("\nInventory Menu")
        print("1. Add or update item")
        print("2. Delete item")
        print("3. View full inventory")
        print("4. View category inventory")
        print("5. View full reorder list")
        print("6. View category reorder list")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            inventory_updates.add_update_item ()
        elif choice == "2":
            inventory_updates.delete_item ()
        elif choice == "3":
            view_full_inventory()
        elif choice == "4":
            view_category_inventory()
        elif choice == "5":
            reorders = inventory_logic.get_all_reorder_lists()
            for category, items in reorders.items():
                print(f"{category.capitalize()} items to reorder:", items)
        elif choice == "6":
            category = choose_category(inventory_data.inventory_categories)

            office = inventory_logic.get_office_reorder_list()
            print("Office items to reorder:", office)
            arts_crafts = inventory_logic.get_office_reorder_list()
            print("Art and craft items to reorder:", arts_crafts)
            science = inventory_logic.get_office_reorder_list()
            print("Science items to reorder:", science)
            organization = inventory_logic.get_office_reorder_list()
            print("Organization items to reorder:", organization)
            pe_lifeskills = inventory_logic.get_office_reorder_list()
            print("P.E. and lifeskills items to reorder:", pe_lifeskills)
            cleaning = inventory_logic.get_office_reorder_list()
            print("Cleaning items to reorder:", cleaning)

        elif choice == "7":
            exit ()


main_menu()


