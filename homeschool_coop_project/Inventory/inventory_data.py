#=====================================================
#Module 1 - Inventory Data
#=======================================================


#Inventory lists
#==========================================
#NOTE:
#All inventory quantities are intentionally set Below reorder levels
#to force reoder detection while testing.
#These values MUST be reset to real numbers before production use.

office_items = ['copy_paper',
                'hole_punch',
                'label_maker',
                'pencil_sharpener',
                'permanent_marker',
                'printer',
                'scissors_adult',
                'staple',
                'stapler']
arts_crafts_items = ['colored_pencils',
                    'construction_paper',
                    'crayon',
                    'dot_marker',
                    'dry_erase_marker',
                    'glitter',
                    'glue_glitter',
                    'glue_liquid',
                    'glue_stick',
                    'marker',
                    'paint_acrylic',
                    'paint_watercolor',
                    'paper_plate',
                    'pipe_cleaner',
                    'popsicle_stick',
                    'scissors_kid',
                    'tape_clear',
                    'tape_washi',
                    'toilet_paper_roll']
science_items = ['baking_soda',
                'beakers',
                'cornstarch',
                'mixing_bowl',
                'mixing_spoon',
                'oil',
                'plastic_cup',
                'plastic_spoon',
                'salt',
                'small_tray',
                'vinegar']
classroom_organization_items = ['binder_coloring_sheets',
                                'binder_cutting_sheets',
                                'binder_dot_sheets',
                                'individual_white_board',
                                'pencil_bag']
play_pe_lifeskills_items = ['bean_bag',
                            'bubbles',
                            'chef_hat',
                            'kitchen_tool_kid']
cleaning_hygiene_items = ['clorox_wipe',
                          'hand_sanitizer',
                          'napkin',
                          'paper_towel']

#print (office_items) #check kept for reference
#print (arts_crafts_items) #check kept for reference

#Inventory quantity & reorder level
office_inventory = {'copy_paper':0,
                'hole_punch':0,
                'label_maker':0,
                'pencil_sharpener':0,
                'permanent_marker':0,
                'printer':0,
                'scissors_adult':0,
                'staple':0,
                'stapler':0}
arts_crafts_inventory = {'colored_pencils':0,
                    'construction_paper':0,
                    'crayon':0,
                    'dot_marker':0,
                    'dry_erase_marker':0,
                    'glitter':0,
                    'glue_glitter':0,
                    'glue_liquid':0,
                    'glue_stick':0,
                    'marker':0,
                    'paint_acrylic':0,
                    'paint_watercolor':0,
                    'paper_plate':0,
                    'pipe_cleaner':0,
                    'popsicle_stick':0,
                    'scissors_kid':0,
                    'tape_clear':0,
                    'tape_washi':0,
                    'toilet_paper_roll':0}
science_inventory = {'baking_soda':0,
                'beakers':0,
                'cornstarch':0,
                'mixing_bowl':0,
                'mixing_spoon':0,
                'oil':0,
                'plastic_cup':0,
                'plastic_spoon':0,
                'salt':0,
                'small_tray':0,
                'vinegar':0}
classroom_organization_inventory ={'binder_coloring_sheets':0,
                                'binder_cutting_sheets':0,
                                'binder_dot_sheets':0,
                                'individual_white_board':0,
                                'pencil_bag':0}
play_pe_lifeskills_inventory = {'bean_bag':0,
                                'bubbles':0,
                                'chef_hat':0,
                                'kitchen_tool_kid':0}
cleaning_hygiene_inventory = {'clorox_wipe':0,
                              'hand_sanitizer':0,
                              'napkin':0,
                              'paper_towel':0}

#print (office_inventory) #check kept for reference
#print (arts_crafts_inventory) #check kept for reference

office_reorder_level = {'copy_paper':1,
                'hole_punch':1,
                'label_maker':1,
                'pencil_sharpener':1,
                'permanent_marker':1,
                'printer':1,
                'scissors_adult':1,
                'staple':1,
                'stapler':1}
arts_crafts_reorder_level = {'colored_pencils':1,
                    'construction_paper':1,
                    'crayon':1,
                    'dot_marker':1,
                    'dry_erase_marker':1,
                    'glitter':1,
                    'glue_glitter':1,
                    'glue_liquid':1,
                    'glue_stick':1,
                    'marker':1,
                    'paint_acrylic':1,
                    'paint_watercolor':1,
                    'paper_plate':1,
                    'pipe_cleaner':1,
                    'popsicle_stick':1,
                    'scissors_kid':1,
                    'tape_clear':1,
                    'tape_washi':1,
                    'toilet_paper_roll':1}
science_reorder_level = {'baking_soda':1,
                'beakers':1,
                'cornstarch':1,
                'mixing_bowl':1,
                'mixing_spoon':1,
                'oil':1,
                'plastic_cup':1,
                'plastic_spoon':1,
                'salt':1,
                'small_tray':1,
                'vinegar':1}
classroom_organization_reorder_level = {'binder_coloring_sheets':1,
                                'binder_cutting_sheets':1,
                                'binder_dot_sheets':1,
                                'individual_white_board':1,
                                'pencil_bag':1}
play_pe_lifeskills_reorder_level = {'bean_bag':1,
                                    'bubbles':1,
                                    'chef_hat':1,
                                    'kitchen_tool_kid':1}
cleaning_hygiene_reorder_level = {'clorox_wipe':1,
                                  'hand_sanitizer':1,
                                  'napkin':1,
                                  'paper_towel':1}
########


inventory_categories ={'office': office_inventory,
                       'arts_crafts': arts_crafts_inventory,
                       'science': science_inventory,
                       'organization': classroom_organization_inventory,
                       'pe_lifeskills': play_pe_lifeskills_inventory,
                       'cleaning': cleaning_hygiene_inventory}




#print (inventory_categories)#check kept for reference
#for key in inventory_categories.keys():
    #print (key)



