class UserManagement:
    # user_name,user_email,address,phone,gender
    def __init__(self,user_name=None,user_email=None,address=None,phone=None,gender=None):
        self.__user_name=user_name# __ means private variable
        self.__user_email=user_email#_means protected
        self.__address=address
        self.__phone=phone
        self.__gender=gender
    #def __init__(self):
        #pass #error because of overriding
    #getter
    def get_user_name(self):
        return self.__user_name
    def get_user_email(self):
        return self.__user_email
    def get_address(self):
        return self.__address
    def get_phone(self):
        return self.__phone
    def get_gender(self):
        return self.__gender
    def set_user_name(self,user_name):
        self.__user_name=user_name
    def set_user_email(self,user_email):
        self.__user_email=user_email
    def set_address(self,address):
        self.__address=address
    def set_phone(self,phone):
        self.__phone=phone
    def set_gender(self,gender):
        self.__gender=gender
    def add_user(self):
        """
        take all the attributes from the user
        create an object of the user management class
        push the object into the list
        :return:
        """
        user_name=input("enter your username: ")
        user_email=input("enter your email address: ")
        address=input("enter your address: ")
        phone=input("enter your phone number: ")
        gender=input("enter your gender: ")
        user_obj=UserManagement(user_name,user_email,address,phone,gender)
        user_data.append(user_obj)
        print("user added successfully")
        #print(user_data[0].get_user_name()) to get the data
        #print(user_data)

        #to view user
    def view_all_user(self):
        """
        TO VIEW THE USERS
        :return:
        """
        for data in user_data:
            print("user_name: ",data.get_user_name(),"\n"
                  "user email: ",data.get_user_email(),"\n"
                  "user address: ",data.get_address(),"\n"
                  "user phone: ",data.get_phone(),"\n"
                  "user gender :",data.get_gender())#so we get the object because we pushed our data as an object into the list

    def update_user(self):
        user_email=input("enter your email address: ")
        for data in user_data:
            if data.get_user_email() == user_email:
                print("please enter the new details")
                data.set_user_name(input("enter your new username: "))
                break
    def delete_user(self):
        user_email=input("enter your email address: ")
        for data in user_data:
            if data.get_user_email() == user_email:
                user_data.remove(data)
                print("user removed successfully")



    #creating a object of class
#user_management = UserManagement("ram", "ram@gmail","hyd","2345344343","male")
user_management = UserManagement()
user_management.set_user_name("amit")
user_management.set_user_email("djdsfjsdh@gmail.com")
print(user_management.get_user_name())
#print(user_management.user_email)
##user_management=UserManagement()
#print(user_management.user_email)#if not passed then it gives output as none#when we protect the email with __it gives error though we have attribute it doesnt give us the output
if __name__ == '__main__':
    print("welcome to code")
    user_data=[]
    user_management=UserManagement()
    #user_management.add_user()
    while True:
        print("1. add user\n"
        "2. view all users\n"
        "3.del_user\n"
        "4.update user\n"
        "5.exit")
        option=int(input("please select: "))

        if option==1:
            user_management.add_user()
        elif option==2:
            user_management.view_all_user()
        elif option==3:
            user_management.delete_user()
        elif option==4:
            user_management.update_user()
        elif option==5:
            break
        else:
            print("please select one of the  valid option")