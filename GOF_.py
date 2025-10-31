'''Subclasses decide which class to instantiate. Add classes with custom capabilities '''

from abc import ABC, abstractmethod

class MobileEnvCapabilities(ABC):
    @abstractmethod
    def start(self):
        pass
class Mylocalenv(MobileEnvCapabilities):
    def __init__(self):
        self.capabilities = {"usb_debug": True, "device_name": "Pixel_5"}

    def start(self):
        print(f"Local Device with capabilities: {self.capabilities}")

class Mysimulatorenv(MobileEnvCapabilities):
    def __init__(self):
        self.capabilities = {"usb_debug": True, "device_name": "Simulator"}
    def start(self):
        print(f"Simulator Device with capabilities: {self.capabilities}")

class Mycloudenv(MobileEnvCapabilities):
    def __init__(self):
        self.capabilities = {"usb_debug": True, "device_name": "Cloud"}

    def start(self):
        print(f"Cloud Device with capabilities: {self.capabilities}")

class MobileEnv(ABC):
    @abstractmethod
    def create_env(self):
        pass
class LocalenvFactory(MobileEnv):
    def create_env(self):
        return Mylocalenv()
class SimulatorenvFactory(MobileEnv):
    def create_env(self):
        return Mysimulatorenv()
class CloudEnvFactory(MobileEnv):
    def create_env(self):
        return Mycloudenv()
if __name__ == '__main__':
    factory = LocalenvFactory()
    env = factory.create_env()
    env.start()

    factory = SimulatorenvFactory()
    env = factory.create_env()
    env.start()

    factory = CloudEnvFactory()
    env = factory.create_env()
    env.start()

