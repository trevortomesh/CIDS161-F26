def main():
    filename = input("Enter the filename for your bird log: ")
    outfile = open(filename, "w")

    while True:
        bird = input("Enter bird name ('done' to exit): ")
        if bird == "done":
            break
        count = int(input("Enter number seen: "))
        outfile.write(f"{bird} | {count}\n")
    outfile.close()

    print("\nReading back your log:")
    print(f"{'Bird':<20} | {'Seen'}")
    print("-" * 31)

    infile = open(filename, "r")
    lines = infile.readlines()
    infile.close()

    total = 0
    for line in lines:
        parts = line.strip().split("|")
        name = parts[0]
        seen = int(parts[1])
        total += seen
        print(f"{name:<20} | {seen}")

    print("-" * 31)
    print(f"Total Birds: {total}")

main()