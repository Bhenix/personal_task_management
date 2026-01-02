print('Personal Task Manager')
tasks = []

while True:
    print(f'\n\n1. Add Task')
    print('2. View Task')
    print('3. Update Task Status')   
    print(f'4. Exit\n')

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
        print(f'Task added sucessfuly\n\n')
    elif choice ==2:
        if not tasks:
            print('\nNo task available')
        else:
            count = 1
            for task in tasks:
                print(f'{count}. {task['title']} | {task['description']} | Priority: {task['priority']} | Status: {task['status']}')
                count +=1
    elif choice ==3:
        if not tasks:
            print('\nNo task available')
        else:
            count = 1
            for task in tasks:
                print(f'{count}. {task['title']} | {task['description']} | Priority: {task['priority']} | Status: {task['status']}')
                count +=1
        update = int(input('Enter the task number to update status: '))
        if update < 1 or update > len(tasks):
            print('\nInvalid task number')
        else:
            tasks[update - 1]['status'] = 'Completed'
            print('Task marked as complete')


    elif choice ==4:
        print(f'\nThank you for using our service\n')
        break





