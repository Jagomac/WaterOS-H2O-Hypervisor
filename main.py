from core.manager import WaterOSManager
from modules.tank import Tank
from interface.cli import CLI

system = WaterOSManager()

tank1 = Tank(capacity=100)
tank2 = Tank(capacity=200)

system.register_module("tank1", tank1)
system.register_module("tank2", tank2)

cli = CLI(system)
cli.run()
