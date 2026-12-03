try:
    f = open("student.txt", "r")

    print("File Name:", f.name)
    print("File Mode:", f.mode)

    print("Read Method:")
    print(f.read())

    f.seek(0)

    print("Readline Method:")
    print(f.readline())

    f.seek(0)

    print("Readlines Method:")
    print(f.readlines())

    f.seek(0)

    print("Current Position:", f.tell())

    f.seek(5)

    print("Position After Seek:", f.tell())

    f.close()

except FileNotFoundError:
    print("File Not Found")

except PermissionError:
    print("Permission Denied")

else:
    print("File Operations Successful")

finally:
    print("File Operation Completed")