class myStack:
  # Time complexity of each of the operation
  # push: amortized O(1)
  # pop: O(1)
  # peek: O(1)
  # size: O(1)
  # show: O(1) to return list reference, O(n) to print or copy all items

  # Space complexity of each of the operation
  # push: O(1)
  # pop: O(1)
  # peek: O(1)
  

     def __init__(self):
         self.stack = []

     def isEmpty(self):
          #check the length, if greater than 0 then stack is not empty and return false otherwise True
          return len(self.stack) == 0
         
     def push(self, item):
          #inserts item top of the list
          self.stack.append(item)
         
     def pop(self):
          #First checks if stack is empty or not. Then pops top element of the stack.
          if not self.isEmpty():
               return self.stack.pop()
          return None
        
     def peek(self):
          #Returns top element of the stack.
          if not self.isEmpty():
               return self.stack[-1]
          return None
        
     def size(self):
          #returns the length of stack.
          return len(self.stack)
         
     def show(self):
          #returns the stack.
          return self.stack
         

s = myStack()
s.push('1')
s.push('2')
print(s.pop())
print(s.show())
