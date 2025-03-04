def find_max_min(myList):
    myList.sort()
    return (myList[-1],myList[0])

print( find_max_min([5, 3, 8, 1, 6, 9]) )


"""
    EXPECTED OUTPUT:
    ----------------
    (9, 1)
    
"""