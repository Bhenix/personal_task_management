import json
FILE_NAME = 'tasks.json'
def load_tasks():
    try:
        with open(FILE_NAME, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []
def save_tasks(tasks):
    with open(FILE_NAME, 'w') as file:
        json.dump(tasks,file, indent=4)
    
tasks = load_tasks()

while True:
    print('Personal Task Manager')

    print(f'\n\n1. Add Task')
    print('2. View Task')
    print('3. Update Task Status')   
    print('4. Delete Task ')
    print(f'5. Exit\n')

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
        save_tasks(tasks)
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
                save_tasks(tasks)
                print('Task marked as complete')
    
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
        print(f'\nThank you for using our service\n')
        break





