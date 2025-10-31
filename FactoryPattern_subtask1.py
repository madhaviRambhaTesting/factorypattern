'''Using factory pattern, write code to initialise it to for your customised enviornments
i.e. local, simulator/emulator or cloud implementations.'''
from abc import ABC, abstractmethod
class MobileEnivornments(ABC):
    @abstractmethod
    def start(self):
        pass
class MyLocalEnvironment(MobileEnivornments):
    def start(self):
        print("MyLocalEnvironment")
class MySimulator(MobileEnivornments):
    def start(self):
        print("MySimulator")
class MyCloudEnvironment(MobileEnivornments):
    def start(self):
        print("MyCloudEnvironment")


#Factory immplimentation
class MobileEnivornmentsFactory:
    @staticmethod
    def get_enivornments(envtype):
        if envtype == "local":
            return MyLocalEnvironment()
        elif envtype == "simulator":
            return MySimulator()
        elif envtype == "cloud":
            return MyCloudEnvironment()
        else:
            raise ValueError("Invalid envtype")
if __name__ == '__main__':
    myenv=MobileEnivornmentsFactory.get_enivornments("local")
    myenv.start()
    myenv=MobileEnivornmentsFactory.get_enivornments("simulator")
    myenv.start()
    myenv=MobileEnivornmentsFactory.get_enivornments("cloud")
    myenv.start()



