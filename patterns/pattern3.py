def pattern(n):
    for row in range (1, n+1):
        for col in range(row):
            print(col+1, end = " ")
        print()

pattern(5)
