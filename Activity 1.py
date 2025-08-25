class myClass:
    _privateVar=27

    def __privMeth(self):
        print("Inside class myClass")
    
    def hello(self):
        print("private variable value:",myClass._privateVar)
    
foo=myClass()
foo.hello()
foo.__privMeth  # This will raise an AttributeError