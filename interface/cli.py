class CLI:
    def __init__(self, manager):
        self.manager = manager

    def run(self):
        print("\n🌊 WaterOS_H2O Hypervisor Control Console 🌊")
        print("Simulating system control, resource allocation, and scheduling\n")
        
        while True:
            command = input(">> ").strip().lower()

            if command == "exit":
                print("Shutting down...")
                break

            elif command == "help":
                print("""
Commands:
- start [module]
- fill [module] [amount]
- cycle
- status
- exit
                """)

            elif command.startswith("start"):
                parts = command.split()
                if len(parts) == 2:
                    name = parts[1]
                    if name in self.manager.modules:
                        self.manager.modules[name].start()
                    else:
                        print("[ERROR] Module not found")

            elif command.startswith("fill"):
                parts = command.split()
                if len(parts) == 3:
                    name = parts[1]
                    try:
                        amount = int(parts[2])
                        self.manager.allocate_water(name, amount)
                    except ValueError:
                        print("[ERROR] Amount must be a number")

            elif command == "cycle":
                self.manager.run_scheduler_cycle()

            elif command == "status":
                self.manager.status()

            else:
                print("Unknown command. Type 'help'.")
