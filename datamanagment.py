def get_data(username):

    file = open("data/users.txt")
    for i in file.read().split("\n"):
        print(i.split(",")[0])
        if i.split(",")[0] == username:
            return i.split(",")
    return None

def addUser(username, password):
    file = open("data/users.txt", "a")
    file.write(username+","+password+"\n")

