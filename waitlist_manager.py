# Create a Node class to represent each customer in the waitlist
class Node:
    def __init__(self, name):
        self.name = name
        self.next = None

    '''
    A class representing a node in a linked list.
    Attributes:
        name (str): The name of the customer.
        next (Node): A reference to the next node in the list.
    '''
    
    



# Create a LinkedList class to manage the waitlist
class LinkedList:
    def __init__(self):
        self.head = None
          
    def add_front(self, name):
        new_node = Node(name)
        self.head = new_node
    
    def print_list(self, name=None):
        current = self.head
        found = False

        if not current:
            print("The waitlist is empty.")
            return

        while current:
            if name is None or current.name == name:
                print(f' - {current.name}')
                found = True
            current = current.next

        if name is not None and not found:
            print(f"{name} not found")
    
    def add_end(self, name):
        new_node = Node(name) 
        if self.head is None:
            self.head = new_node
        else:
            current = self.head          
            while current.next:          
                current = current.next
            current.next = new_node
        print(f'{name} added to the end of the waitlist')
        

    def remove(self, name):
        current = self.head
        previous = None

        while current is not None:
            if current.name == name:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                print(f"Removed {name} from the waitlist")
                return
            previous = current
            current = current.next

        print(f"{name} not found")
    '''
    A class representing a linked list to manage a waitlist.
    Attributes:
        head (Node): The first node in the linked list.
    Methods:
        add_front(name): Adds a customer to the front of the waitlist.
        add_end(name): Adds a customer to the end of the waitlist.
        remove(name): Removes a customer from the waitlist by name.
        print_list(): Prints the current waitlist.
    '''
    


def waitlist_generator():
    # Create a new linked list instance
    waitlist = LinkedList()   
    
    while True:
        print("\n--- Waitlist Manager ---")
        print("1. Add customer to front")
        print("2. Add customer to end")
        print("3. Remove customer by name")
        print("4. Print waitlist")
        print("5. Exit")
        
        choice = input("Choose an option (1–5): ")
        
        if choice == "1":
            name = input("Enter customer name to add to front: ")
            # Call the add_front method
            waitlist.add_front(name)
            

        elif choice == "2":
            name = input("Enter customer name to add to end: ")
            # Call the add_end method
            waitlist.add_end(name)

        elif choice == "3":
            name = input("Enter customer name to remove: ")
            # Call the remove method
            waitlist.remove(name)
            
        elif choice == "4":
            print("Current waitlist:")
            # Print out the entire linked list using the print_list method.
            waitlist.print_list(name)
            
            

        elif choice == "5":
            print("Exiting waitlist manager.")
            break
        else:
            print("Invalid option. Please choose 1–5.")

# Call the waitlist_generator function to start the program
waitlist_generator()
'''
Design Memo: Write Your Design Memo Include a 200–300 word response in your code or in a .txt file:
- How does your list work?

I made a linked list, which makes a waitlist with names by selecting from a menu what you want to do. 
Either add to the front or back, remove it, or print the waitlist. And then only needs a name and does with it what you asked.  
In the remove function, I start at the first node of the linked list and then ask if it equals the same as the name that is inputted, and if not, we go to the next node and check that. 
If one of the nodes equals the name, it is removed, and if not, we let the user know that the name is not in the waitlist.

- What role does the head play?

The head is the first node in the linked list, and that is where you start most of your functions. 
You start by checking the head and do with that information what the function is supposed to do. 

- When might a real engineer need a custom list like this?

When an engineer needs to be able to allocate memory independently without needing to allocate all the space at once. 
Engineers might want to use it if they have to modify the structure a lot or be able to remove items from the list without having to mess up the whole list. 
A great example to use a linked list is to teach about pointer logic.

'''


