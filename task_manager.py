print('Personal Task Manager')
tasks = []
while True:
    print(f'\n\n1. Add Task')
    print('2. View Task')
    print(f'3. Exit\n')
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
        print(f'\nThank you for using our service\n')
        break





