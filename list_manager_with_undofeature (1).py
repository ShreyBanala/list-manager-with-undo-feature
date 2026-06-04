from collections import deque 
#spaces fixed 

def undo (my_list, completed_tuple,track_history):
    action, task= track_history.pop()
    if action == "Add" :
        my_list.remove(task)
        return completed_tuple
    if action == "Remove": 
        my_list.append(task)
        return completed_tuple
    if action == "Complete" : 
        list_conversion = list(completed_tuple)
        list_conversion.remove(task)
        completed_tasks=tuple(list_conversion)
        my_list.append(task) 
        return completed_tasks



def complete (to_do_list,completed_tasks,track_history):
    if not to_do_list:
        print("No tasks to complete") 
        return completed_tasks
    task_lookup=input("Which task should be marked as complete: ")
    for index in range(len(to_do_list)):
        if to_do_list[index]==task_lookup:
            store_value=to_do_list.pop(index)
            short_tuple=(store_value,)
            combined_tuple=completed_tasks+short_tuple #removed first line
            track_history.append(("Complete",store_value))
            return combined_tuple

    print ("Task does not exist")
    return completed_tasks
	       
	       
   


def main():
    my_list = []
    completed_tasks = ()
    track_history = deque() 
    set_condition = True
    start_manager = " "

    while set_condition:
        start_manager = input(
            "\nWhat would you like to do for the to-do list:\n"
            "1.) Add Task\n"
            "2.) Remove Task\n"
            "3.) Display all Tasks\n"
            "4.) Complete Tasks\n"
            "5.) Display completed tasks\n"
            "6.) Undo action \n"
            "7.) Log Out \n"
        )
        if start_manager == "1":
            task = input('Enter the task to add: ')
            if task in my_list:
                print ("Task already exists")
            else:
                my_list.append(task)
                track_history.append(("Add" ,task))
        elif start_manager == "2":
            task = input('Enter the task to remove: ')
            if task in my_list:
                my_list.remove(task)
                track_history.append(("Remove" ,task))
            else:
                print('Task does not exist.')
        elif start_manager == "3":
            if my_list:
                for index, task in enumerate (my_list,start=1): #enumerate instead of range
                    print(f"{index}.{task}")
            else:
                print('No tasks in the to-do list.')
        elif start_manager == "4":
            completed_tasks = complete(my_list, completed_tasks,track_history)
        elif start_manager== "5":
            if not completed_tasks:
                print ("List of completed tasks is empty")
            else:
                print(completed_tasks)
        elif start_manager == "6":
            completed_tasks=undo(my_list,completed_tasks,track_history)
        elif start_manager == "7":
            set_condition=False 
            print("Goodbye!")
        else:
            print('Invalid option')
            


if __name__ == '__main__':
    main()
	
