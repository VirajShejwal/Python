def Area(pI=3.14, Radius):               # Error
    Result =None
    Result = pI * Radius * Radius
    return Result
    
def main():
    Ans = Area(10.5)
    print(Ans)

    Ans = Area(10.5, 7.5)
    print(Ans)

    Ans = Area(pI = 7.5, Radius=10.5)
    print(Ans)

if __name__ == "__main__":
    main()