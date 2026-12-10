point =(10,20)
match point:
    case(0,0):
        print("Origin")
    case(x,0):
        print("X-axis at", x)   
    case(0,y):
        print("Y-axis at", y)
    case(x,y):
        print("Point:", x, y)
