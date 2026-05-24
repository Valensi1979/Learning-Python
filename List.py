def main():
  
    #list definition
    numbers = [1,2,3,4]
    print(len(numbers))

    for i in range(len(numbers)):
        numbers[i]=numbers[i]*2
    print(numbers)
if __name__ == '__main__':
    main()