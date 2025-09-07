# Step 1: Get number of students
no = int(input("Enter the number of students: "))

# Step 2: Open file in write mode
file = open("output_data.txt", "w")

# Step 3: Collect data and write to file
for i in range(1, no + 1):
    print(f"\nFor student {i}")
    name = input("Enter name: ")
    score = input("Enter the score: ")

    data_format = "Name: " + name + " Score: " + score
    file.write(data_format + "\n")

file.close()

# Step 4: Read and display data
read_file = open("output_data.txt", "r")
data = read_file.read()
print("\nContents of output_data.txt:")
print(data)
read_file.close()
