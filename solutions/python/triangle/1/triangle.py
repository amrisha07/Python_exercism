def equilateral(sides):
    x = set()
    is_triangle = isTriangle(sides)
    for side in sides:
        if side>0:
          x.add(side)  
    if is_triangle and len(x) == 1:
        return True
    else:
        return False
    

def isosceles(sides):
    x = set()
    is_triangle = isTriangle(sides)
    is_equilateral = equilateral(sides)
    
    for side in sides:
        if side>0:
          x.add(side)  
            
    if is_equilateral :
        return True
    
    if is_triangle and len(x) == 2:
        return True
    else:
        return False


def scalene(sides):
    x = set()
    is_triangle = isTriangle(sides)
    
    for side in sides:
        if side>0:
          x.add(side) 
            
    if is_triangle and len(x) == 3:
        return True
    else:
        return False

def isTriangle(sides):
    x = sides[0]
    y = sides[1]
    z = sides[2]
    
    if ((x+y)>=z) and ((y+z)>=x) and ((z+x)>=y):
        return True
    else:
        return False
        
    
