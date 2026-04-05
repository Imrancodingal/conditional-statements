#ask the user if the student was sick
is_sick=input("Is the student sick?")
if  is_sick=="yes":
    print("the student is allowed to do the exam because he is sick")
 #student is not sick
else:
    #another condition used to check student attedance  
    attendance=input("enter the student attendance:")
    if attendance=="good":
        print("the student is allowed to do the exam because he has good attention")
    else :
         print("the student is not allowed to do the exam because he is not sick")
         




