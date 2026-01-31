#create a square cass

#def square():
	#side_length = side_length


#another example
#name = "john"
#print(name.upper())	



class Square:
	def __init__ (self, side_length) :
 		self.side_length = side_length 
 	
	def area(self):
 		return(self.side_length * self.side_length)
 	
	def perimeter(self):
 			return(self.side_length * 4)
 	
	def report(self):
 		print (f"side length: {self.side_length}")
 		print( f"area: {self.area()}")
 		print(f"perimeter : {self.perimeter()}")
 				


 #instantiate the class
 #assign variable
my_square = Square (465)
my_square.report()
#print (f"perimeter :{my_square.perimeter()}")
#print(f" Area : {my_square.area()}")		
#print(f"side length : {my_square.side_length}")