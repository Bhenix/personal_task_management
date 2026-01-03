import json
FILE_NAME = 'tasks.json'
def load_tasks():
    try:
        with open(FILE_NAME, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    
def save_tasks(task):
    with open(FILE_NAME, 'w') as file:
        json.dump(task,file, indent=4)
    
tasks = load_tasks()

while True:
    print('\nPersonal Task Manager')

    print(f'\n1. Add Task')
    print('2. View Task')
    print('3. Update Task Status')   
    print('4. Delete Task ')
    print('5. Filter Task ')
    print('6. Task Statistics ')
    print(f'7. Exit\n')

    choice = int(input('Enter a number to select your choice: '))
    if choice ==1:
        title = input('Enter what you want to do: \n')
        description = input('Describe what you are about to do: \n')
        priority = input('What is the priority of this task [High, Medium, Low]: \n')
        status = 'Pending'
        data = {
            'title': title,
            'description': description,
            'priority': priority,
            'status':status
            }
        
        tasks.append(data)
        save_tasks(tasks) # After adding the tasks, this save the task to the file
        print(f'Task added sucessfuly\n\n')
    elif choice ==2:
        if not tasks:
            print('\nNo task available\n')
        else:
            count = 1
            for task in tasks:
                print(f'\n{count}. {task['title']} | {task['description']} | Priority: {task['priority']} | Status: {task['status']}')
                count +=1
    elif choice ==3:
        if not tasks:
            print('\nNo task available\n')
        else:
            count = 1
            for task in tasks:
                print(f'\n{count}. {task['title']} | {task['description']} | Priority: {task['priority']} | Status: {task['status']}')
                count +=1
            update = int(input('Enter the task number to update status: '))
            if update < 1 or update > len(tasks):
                print('\nInvalid task number\n')
            else:
                tasks[update - 1]['status'] = 'Completed'
                save_tasks(tasks) # After updating the task, this saves the updated task to the file
                print(f'Task {tasks[update - 1]['title']} marked as completed')
    
    elif choice ==4:
        if not tasks:
            print('\nNo task available\n')
            
        else:
            count = 1
            for task in tasks:
                    print(f'\n{count}. {task['title']} | {task['description']} | Priority: {task['priority']} | Status: {task['status']}')
                    count +=1
            del_ = int(input('Enter the task number to delete it: '))
            if del_ < 1 or del_ > len(tasks):
                print('\nInvalid task number\n')
            else:
                index = del_ -1
                tasks.pop(index)
                save_tasks(tasks)
                print('\nSuccessfully deleted Task\n')
    elif choice ==5:
        if not tasks:
            print('\nNo task available\n')
        else:
            print('\nFilter by:')
            print('1. Status')
            print('2. Priority')
            filter_choice = int(input('Choose filter option: '))

            if filter_choice == 1:
                status_filter = input('Enter status (Pending/Completed): ').capitalize()
                found = False
                for task in tasks:
                    if task['status'] == status_filter:
                        print(f"- {task['title']} | {task['description']} | Priority: {task['priority']} | Status: {task['status']}")
                        found = True
                if not found:
                    print('\nNo tasks match this status')

            elif filter_choice == 2:
                priority_filter = input('Enter priority (High/Medium/Low): ').capitalize()
                found = False
                for task in tasks:
                    if task['priority'] == priority_filter:
                        print(f"- {task['title']} | {task['description']} | Priority: {task['priority']} | Status: {task['status']}")
                        found = True
                if not found:
                    print('\nNo tasks match this priority')

            else:
                print('\nInvalid filter option')
    elif choice == 6:
            if not tasks:
                print(f'\nNo tasks available for statistics')
            else:
                total_tasks = len(tasks)
                status_count = {'Pending': 0, 'Completed':0}
                priority_count = {'High':0, 'Medium':0, 'Low': 0}
                for task in tasks:
                    if task['status'] in status_count:
                        status_count[task['status']] += 1

                    if task['priority'] in priority_count:
                        priority_count[task['priority']] +=1

                print(f'Total tasks: {total_tasks}')
                print(f'Pending tasks: {status_count["Pending"]}')
                print(f'Completed tasks: {status_count["Completed"]}')
                print(f'High priority tasks: {priority_count["High"]}')
                print(f'Medium priority tasks: {priority_count["Medium"]}')
                print(f'Low priority tasks: {priority_count["Low"]}')

    elif choice ==7:
        print(f'\nThank you for using our service\n')
        break





