#=========================================
#Module1 other details
#===============================

#class project name and due date, print in readable way------done moved to module1_workorders.py
#create a dictionary representing a class schedule, eg "Math":"Mon 10am" and print it -------done moved to module1_workorders.py
#write function to add project to a list add_project(project_list,project_name)
#write a function schedule_check(day) that prints which class is scheduled
#loop over class schedule dictionary and print each class and its day, 
# create a while loop that keeps asking for a new project until the user types "done"
#create class project with attributes: name, due_date, teacher
#===========================

#import items and quantity from Module1_inventory
from Inventory import inventory_data

#TEST -access individual variables
print(f'printer_has_a_quantity_of:{inventory_data.office_inventory['printer']}')
print(f'crayon_has_a_quantity_of:{inventory_data.arts_crafts_inventory['crayon']}')
print(f'salt_has_a_quantity_of:{inventory_data.science_inventory['salt']}')
print(f'pencil_bag_has_a_quantity_of:{inventory_data.classroom_organization_inventory['pencil_bag']}')
print(f'bubbles_has_a_quantity_of:{inventory_data.play_pe_lifeskills_inventory['bubbles']}')
print(f'napkin_has_a_quantity_of:{inventory_data.cleaning_hygiene_inventory['napkin']}')

#TEST -access dictionaries
#print(f'Total_inventory_dictionary:{Module1_inventory.science_inventory}')
#print(f'Oil_has_a_quantity_of:{Module1_inventory.science_inventory['oil']}')