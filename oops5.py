class DemoClass:
    def display(self):
        print("Demo Class");

class DemoClass2(DemoClass):
    def display(self):
        super().display()
        print("Demo Class2");

obj = DemoClass2();
obj.display();