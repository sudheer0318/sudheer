from abc import ABC, abstractmethod
class Website(ABC):
    @abstractmethod
    def loginpage(self):
        pass
    @abstractmethod
    def account(self):
        pass
    '''
class A(Website):
    def loginpage(self):
        print("Hi")
    def account(self):
        print("My work is done")    '''
ob=Website()
