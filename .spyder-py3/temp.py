class Employee:
        status = ""
        def __init__(self, name="Bryan Dadidu", age="25", salary="800000", status="Employee"):
            self.name = name;
            self.age  = age;
            self.salary = salary;
            self.status = status;

        def showInfo(self):
            print ("Name: {0}.".format (self .name))
            print ("Age: {0}.".format (self.age))
            print("Salary: {0}.".format (self .salary))
            print ("status: (0}.".format (self.status))
        def set_status (self,status):
            self.status = status;

        def get_status(self) :
            return self.status

    test1 = Employee ()
    test1.showInfo ()

    test2 = Employee ("Sammy Taju" )
    test2.showInfo()
    test2.set_status ("Single" )
    print (test2.get_status())

    test3 = Employee("Alexander", 18)
    test3.showInfo ()
    test3.set_status("Single")
    print (test3. get_status())

    test4 = Employee("Alexander",18,500000)
    test4.showInfo ()
    print (test4.get_status())

    test5 - Employee ("Alex", 18,100000, "Single")
    test5.showInfo()
    test5.set_status ("Single")
    print (test5.get_status())
