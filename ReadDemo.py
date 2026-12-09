def main():
    infile = open("Presidents.txt", "r")
    print("(1) Using read(): ")
    print(infile.read())
    infile.close()

    infile = open("Presidents.txt","r")
    print("\n(2) Using read(number): ")
    s1 = infile.read(4)
    print(s1)
    s2 = infile.read(10)
    print(s2)
    print(repr(s2))
    infile.close()

    infile = open("Presidents.txt","r")
    print("\n(3) Using readline(): ")
    line1 = infile.readline()
    line2 = infile.readline()
    line3 = infile.readline()
    line4 = infile.readline()
    line5 = infile.readline()
    line6 = infile.readline()
    print(repr(line1))
    print(repr(line2))
    print(repr(line3))
    print(repr(line4))
    print(repr(line5))
    print(repr(line6))
    infile.close()

    infile = open("Presidents.txt", "r")
    print("\n(4) Using readlines()")
    preslist = infile.readlines()
    print(preslist)
    infile.close()

    presnums = [42, 43, 44, 45, 46, 47]
    for i in range(0,6):
        print("President", preslist[i].rstrip("\r\n"), "was the", i+42,
            "president of the United States")
    #print(preslist[1])



main()