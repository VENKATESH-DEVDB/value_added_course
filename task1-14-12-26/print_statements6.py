user_cret={1234:'Alice',5678:'Nicole',2345:'Paul'}

name = input("enter your name")
paswd=int(input("enter your pssword"))

for i,j in user_cret.items():
    if name == j :
        if paswd == i:
            print("login correct")
            break
        else:
            print("incorrect password")
            break
    else:
        print("incorrect name")
        break 
