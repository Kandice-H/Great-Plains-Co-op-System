#================================================================================
#Check for reorders needed 
# ===========================================
from . import inventory_data

#making items to reorder list
#I want to define that using the parameters inventory and reorder level.
def items_to_reorder(inventory,reorder_level):
   
#where list will be stored in system.
   to_reorder = [] 

#return the list instead of printing
#This is the calculation to get items.
#I want to compare all items from inventory with all items in reorder level 
#then send those items into blank "storage" list ro_reorder
   for item in inventory:
      if inventory[item]<= reorder_level[item]:
         to_reorder.append(item) 
   return to_reorder 
        
#create each list per group
office_reorder_list = items_to_reorder(inventory_data.office_inventory,inventory_data.office_reorder_level)
arts_crafts_reorder_list = items_to_reorder(inventory_data.arts_crafts_inventory,inventory_data.arts_crafts_reorder_level)
science_reorder_list = items_to_reorder(inventory_data.science_inventory,inventory_data.science_reorder_level)
classroom_organization_reorder_list = items_to_reorder(inventory_data.classroom_organization_inventory,inventory_data.classroom_organization_reorder_level)
play_pe_lifeskills_reorder_list = items_to_reorder(inventory_data.play_pe_lifeskills_inventory,inventory_data.play_pe_lifeskills_reorder_level)
cleaning_hygiene_reorder_list = items_to_reorder(inventory_data.cleaning_hygiene_inventory,inventory_data.cleaning_hygiene_reorder_level)

#this should print list specific for the group selected.
#NOTE: checks kept for reference
#print('Office_items_to_reorder',office_reorder_list)
#print('Arts_crafts_items_to_reorder',arts_crafts_reorder_list)
#print('Science_items_to_reorder',science_reorder_list)
#print('Classroom_organization_items_to_reorder',classroom_organization_reorder_list)
#print('PE_Lifeskills_items_to_reorder',play_pe_lifeskills_reorder_list)
#print('Cleaning_items_to_reorder',cleaning_hygiene_reorder_list)

#print individual category reorder list
def get_reorder_list (category):
   inventory = getattr(inventory_data, f"{category}_inventory")
   reorder_level = getattr(inventory_data, f"{category}_reorder_level")
   return items_to_reorder(inventory, reorder_level)
#


#print all categories reorder list
def get_all_reorder_lists():
    categories = inventory_data.inventory_categories
    results = {}

    for cat in categories:
        inventory = getattr(inventory_data, f"{cat}_inventory")
        reorder_level = getattr(inventory_data, f"{cat}_reorder_level")
        results[cat] = items_to_reorder(inventory, reorder_level)

    return results

#print individual category inventory list
def get_inventory_list(category):
    if category not in inventory_data.inventory_categories:
        print("Invalid category")
        return None

    return inventory_data.inventory_categories[category]

#print all categories inventory list
def get_all_inventory_lists():
    results = {}

    for category, items in inventory_data.inventory_categories.items():
        results[category] = items

    return results
