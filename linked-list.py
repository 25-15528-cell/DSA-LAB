#Create a class that is used as the basis for the Node object
class Node:
    def __init__(self, data):
        self.data = data 
        self.next = None 

def insertNodeAtTheBeginning(data):
    global head 
    newNode = Node(data)
    
    if(head == None): 
        head == newNode 
    else:
        newNode.next = head 
        head = newNode 
        
def insertNodeAtTheEnd(data):
    global head 
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        current = head
        while(current.next != None):
            current = current.next
        current.next = newNode
        
def traverseLinkedList():
    current = head 
    while (current):
        print(current.data, end=" -> ")
        current = current.next 
        
node1 = Node('Buksan mo by Willie Revillame')
head = node1
traverseLinkedList()
        
def insertNodeAtTheGivenNode(data, node):
    global head 
    newNode = Node(data)
    
    if(head == Node):
        head = newNode
    else:
        current = head
        prev = head
        
        while(prev.data != node):
            prev = current
            current = current.next
            
            if(current == None):
                print('The node does not exist')
                return
        
    newNode.next = current
    prev.next = newNode

node1 = Node('Buksan mo by Willie Revillame')
head = node1

insertNodeAtTheBeginning('Ale by The Bloomfields') 
insertNodeAtTheBeginning('You Are The One by Toni Gonzaga')
insertNodeAtTheBeginning('Puso by Rob Deniel')
insertNodeAtTheEnd('Reckless by Madison Beer')
insertNodeAtTheEnd('Multo by Cup of Joe')
insertNodeAtTheGivenNode('Tensionado by Soapdish','You Are The One by Toni Gonzaga')


traverseLinkedList()