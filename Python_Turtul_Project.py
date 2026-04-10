# import random

# userTried = 1;
# userNumber = int(input("Enter a number between 1 and 10 : "));
# randNum = random.randint(1,10);

# while True:
#      if(userNumber > randNum):
#         print("Too high try again")
#         userTried +=1;
#         userNumber = int(input("Enter a number between 1 and 10 : "));
#      elif(userNumber < randNum):
#         userTried +=1;
#         print("Too low try again")
#         userNumber = int(input("Enter a number between 1 and 10 : "));
#      elif(userNumber == randNum):
#         print("Congratulations! You guessed the right number. But you tried for " + str(userTried) + " times")
#         break;
        
        
        
        
        
        
        
        
        
        
# # def checkNumber(comNum,userNum):
# #     if(userNum > comNum):
# #         userTried +=1;
# #         return 1
# #     elif(userNum < comNum):
# #         userTried +=1;
# #         return 2
# #     elif(userNum == comNum):
# #         return 3
    

# # while userNumber != randNum:
# #     isTrue=checkNumber(randNum,userNumber);
# #     if(isTrue == 3):
# #         print(f"So finally you guess the right number : {randNum} , you tried for {userTried} times")
# #         quit()
# #     elif(isTrue == 1):
# #         print("Your number is greater than the random number");
# #         userNumber = int(input("Enter a number again between 1 and 10 : "));
# #     elif(isTrue == 2):
# #         print("Your number is less than the random number");
# #         userNumber = int(input("Enter a number again between 1 and 10 : "));

    
# import fileinput

# with open("story.txt","r") as f:
#    story =  f.read();
# start_word = "<";
# end_word = ">";
# word_index = -1;
# wordSet = set();

# for ind,item in enumerate(story):
#     if item == start_word:
#         word_index = ind;
#     if item == end_word and word_index !=-1:
#         wordSet.add(story[word_index:ind + 1])
#         word_index = -1

# # print(word);
# print("wordSet",wordSet)
# answers = {};
# for itemWord in wordSet:
#     UserAnswer = input(f"Enter a word for {itemWord} : ");
#     answers[itemWord] = UserAnswer


# for wordRepl in wordSet:
#     print(answers[wordRepl])
#     finalStory= story.replace(wordRepl,answers[wordRepl])

# print(finalStory)
# with open("story.txt","w") as file:
#     file.write(finalStory)



# import enum
# from cryptography.fernet import Fernet
# key = Fernet.generate_key();

# try:
#     with open("key.key","rb") as keFile:
#         key = keFile.read()
# except FileNotFoundError:
#     key = Fernet.generate_key()
#     with open("key.key","wb") as keFile:
#         keFile.write(key)

# passFernet = Fernet(key)
# def add(name,pwd):
#     encodePwd = pwd.encode();
#     encryptedPassword = passFernet.encrypt(encodePwd).decode();
#     with open("password.txt",'a') as file:
#         file.write(f"{name}|{encryptedPassword}\n")
# def view():
#     with open("password.txt",'r') as file:
#         for ind,cred in enumerate(file.readlines()):
#             name, passw = cred.strip().split("|")
#             decryptedPassword = passFernet.decrypt(passw.encode()).decode()
#             print(f"Pass : {ind + 1} = Name : {name} | Password : {decryptedPassword}")

# while True:
#     userInput = input("What do you want to do? add/view/exit : ").lower();
#     if userInput == "add":
#         Name = input("Enter Name : ");
#         Pwd = input("Enter Password : ");
#         add(Name,Pwd)
#     elif userInput == "view":
#         view()
#     elif userInput == "exit":
#         break



# generate_key  = Fernet.generate_key();
# passKey = Fernet(generate_key)
# # with open("ky.key","rb") as fileBi:
# #   redBi =   fileBi.read()  
# #   decrypt = Fernet.decrypt(redBi)
# #   print(decrypt)
# myName = b"saddique khan";
# encryptedData=passKey.encrypt(myName)
# decryptedData = passKey.decrypt(encryptedData)
# is_Byte="12".encode()
# print(is_Byte)


# name = "Developer"

# for item in name:
#     print(name[0:4])


# racer = input("Enter a number 2 : 10 = ");
# if racer.isdigit():
#     racer = int(racer)
#     if  2<=racer<=10:
#         print("Number is right");
#     else:
#         print("Number is wrong");
    
import turtle
import time
import random
def get_turtul_quantity ():
    while True:
        quantity = input("Enter number between 2 and 5 : ");
        if(quantity.isdigit()):
            quantity = int(quantity);
            if 2<=quantity<=5:
                return  quantity;
            else:
                print("Enter a range number")
                continue
        else:
            print("Enter a valid digit");
            continue
def init_turtul ():
    HEIGHT,WIDTH = 500,500;
    screen = turtle.Screen();
    screen.setup(WIDTH,HEIGHT)
    screen.title('SaddiDev Turtle Race')  
actQTY = get_turtul_quantity();
init_turtul();
colors = ["blue","pink","red","green","black"];
def createTurtul (color):
    collectTurtul =[];
    spacingX = 400//(len(color) + 1);
    for i,turt in enumerate(color):
        turtulDir = turtle.Turtle();
        turtulDir.shape('turtle')
        turtulDir.color(turt)
        turtulDir.penup();
        turtulDir.setpos(-400//2 + (i + 1) * spacingX,-400//2 + 20)
        turtulDir.left(90);
        turtulDir.pendown();
        collectTurtul.append(turtulDir)
    return collectTurtul
    
def Race():
    tturtuless = createTurtul(colors[:actQTY]);
    while True:
        for tortor in tturtuless:
            decSpe = random.randint(1,20);
            tortor.forward(decSpe);
            x,y=tortor.pos();
            if y > 470 // 2 -10:
                time.sleep(2)
                return  colors[tturtuless.index(tortor)]

print(f"So, the winner color is  : {Race()}")