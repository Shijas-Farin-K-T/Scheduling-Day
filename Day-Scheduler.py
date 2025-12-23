schedules=[]
while True:
    option=int(input("Enter '1' for adding schedule \nEnter '2' for viewing schedules \nEnter '3' for exit\n"))
    if option==1:
        sched=input("Enter a schedule : ")
        if sched!="":
            schedules.append(sched)
    elif option==2:
        if schedules==[]:
            print("No schedules today!")
        else:
            for i in range(len(schedules)):
                print(i+1,".",schedules[i])
    elif option==3:
        print("Exiting Your Schedule Tasker")
        break
    else:print("Invalid entry,Please try again!")