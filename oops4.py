class DemoClass:
    def __init__(self):
        self._name =''
    def  getname(self):
        return self._name;
    def setname(self,name):
        self._name = name

obj = DemoClass();
obj.setname('Rajat')
name = obj.getname();
print(name);