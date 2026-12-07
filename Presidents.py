import os.path

def main():
    prompt = "y"

    if os.path.isfile("Presidents.txt"):
        prompt = input("File exists! Overwrite? (y/n) ")

    if(prompt == "y"):
        outfile = open("Presidents.txt","w")

        print("Writing data to file...")
        # write data to file
        times = eval(input("How many times? "))
        for i in range(0,times):
            outfile.write("Bill Clinton\n")
            outfile.write("George W. Bush\n")
            outfile.write("Barack H. Obama\n")
            outfile.write("Donald J. Trump\n")
            outfile.write("Joe R. Biden\n")
            outfile.write("Donald J. Trump\n")

        outfile.close() #close the output file
    else:
        print("No data written!")
    print("Done!")

main()

