#=============================================
#Module 1 Work Orders
#==========================================================

# work order=for this project,on this date, we need these things, include status update
# must contain: work order id?, class name, date, project name, 
# description/notes, list of items needed (item name and quantity),status (in progress, complete)
# work order = class project                #does not store whole class project!!


#import project_templates 
from project_templates import (christmas_project_items, oobleck_project_items, valcano_project_items)

class workorder:  
        def __init__ (self,class_name,date,project_name,items_needed):
         self.class_name = class_name
         self.date = date
         self.project_name = project_name
         self.items_needed = items_needed
         

        def work_order (self):
             print('Class_subject',self.class_name,
                   'Date',self.date,
                   'Todays_lesson_is',self.project_name,
                   'Items_needed',self.items_needed)
             
#create workorders
work_order1 = workorder('preschool_stem','Dec5','valcanoes', valcano_project_items)
#work_order1.work_order()


work_order2 = workorder('preschool_art','Dec5','Christmas_art', christmas_project_items)
work_order2.work_order()


work_order3 = workorder('preschool_stem','Dec12','Oobleck', oobleck_project_items)
work_order3.work_order()





#=====================================================================================
#class projects-

class projects:
    def __init__(self,name,date,items_needed,teacher):
        self.name = name
        self.date = date
        self.items_needed = items_needed
        self.teacher = teacher

    def project_details(self):
        print (self.name,self.date,self.teacher,self.items_needed)


p1 = projects('volcanoes','Dec5',valcano_project_items,'Kandice')
p1.project_details()


