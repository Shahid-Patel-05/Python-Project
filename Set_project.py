''' Develop a Python program to manage members of three different clubs: Science,
 Arts, and Commerce using the set data structure.
The system should be menu-driven and allow the user to perform various 
operations on club members. Each club should store only unique member names.
The program should provide the following functionalities:
Display all members of each club. 
Display a combined list of all unique members across all clubs. 
Display members who are present in all three clubs. 
Add a new member to a specific club with the following condition: 
If the member already exists in that club, display an appropriate message. 
Remove a member from all clubs with the following condition: 
If the member does not exist in any club, display a warning message. 
Check whether a person is a member of any club and display: 
The club name(s) they belong to 
If not found, display "Not a member of any club" 
Display members who belong to only one club. 
Display members who belong to exactly two clubs. 
Display the total number of members in each club. 
From a given list of students, display those who are not part of any club. 
Identify the club having the highest number of members
If two or more clubs have equal members, display all of them.
Exit the program
The program should ensure that duplicate entries are not allowed and operations 
are performed efficiently using set properties.'''

Science={'Rahul', 'Amit', 'Sneha'}    
Arts={'Sneha', 'Priya', 'Kiran'}
Commerce= {'Amit', 'Kiran', 'Rohit'}

while True:
    print("""--- MENU ---
1. Display Members
2. Show All Unique Members
3. Show Common Members
4. Add Member
5. Remove Member
6. Check Membership
7. Members in Only One Club
8. Members in Exactly Two Clubs
9. Count Members
10. Students Not in Any Club
11. Club with Maximum Members
12. Exit
""")
    choice=int(input("Enter your choice: "))
    if choice==1:
        print("Science: ",Science)
        print("Commerce: ",Commerce)
        print("Arts: ",Arts)
    elif choice==2:
        union=Science|Commerce|Arts
        print(f"Unique members are: {union} ")
    elif choice==3:
        Common=Science&Commerce&Arts
        print(f"Common members are: {Common} ")
    elif choice==4:
        add=input("Enter a Name: ")
        print("""1.Science 
              2.Commerce 
              3.Arts""")
        num=int(input("Enter your choice: "))
        if num==1:
            Science.add(add)
        elif num==2:
            Commerce.add(add)
        elif num==3:
            Arts.add(add)
        else:
            print("Enter Valid Choice")
    elif choice==5:
        name=input("Enter a Name: ")
        print("""1.Science 
              2.Commerce 
              3.Arts""")
        num=int(input("Enter your choice: "))
        if num==1:
            Science.add(name)
        elif num==2:
            Commerce.add(name)
        elif num==3:
            Arts.add(name)
        else:
            print("Enter Valid Choice")
    elif choice==6:
        name=input("Enter a Name: ")
        if name in Science:
            print(f"{name} is Member of Science Club")
        elif name in Commerce:
            print(f"{name} is Member of Commerce Club")
        elif name in Arts:
            print(f"{name} is Member of Arts Club")
        else:
            print("No such Member in any Club")
    elif choice==7:
        one=Science^Commerce^Arts
        print(f"The Members only in one club: {one}")
        


