f = open("demofile.txt")
print(f.readline())
f.close()# Using with statement to automatically close the file after the block of code is executed



with open("demofile.txt") as f:
  print(f.readline())
