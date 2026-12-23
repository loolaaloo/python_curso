#---------------Debugging-------------------
def  main():
    heigth = int(input("What´s the heigth?: "))
    pyramid(heigth)
def pyramid(n):
    for i in range(n):
        print("#" *(i+1))

if __name__ == "__main__":
    main()

#debubbing significa depurar que a su vez en español significa analizar y