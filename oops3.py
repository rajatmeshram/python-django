class DemoClass:
    def display1(self):
        print("Demo Class");

class DemoClass2:
    def display(self):
        print("Demo Class2");

class DemoClass3(DemoClass2,DemoClass):
    def display(self):
        print("Demo Class3");

obj = DemoClass3();
obj.display1();