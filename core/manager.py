class WaterOSManager:
    def __init__(self):
        self.modules = {}

    def register_module(self, name, module):
        self.modules[name] = module
        print(f"[CONTROL CENTER] {name} added.")

    def start_all(self):
        print("[CONTROL CENTER] Starting all systems...")
        for name, module in self.modules.items():
            module.start()

    def status(self):
        print("\n========== SYSTEM STATUS ==========\n")

        for name, module in self.modules.items():
            print(f"{name.upper():<10} → {module.status()}")

        print("\n==================================\n")

    def allocate_water(self, name, amount):
        if name not in self.modules:
            print("[HYPERVISOR ERROR] Module not found")
            return

        module = self.modules[name]

        if not module.running:
            print(f"[HYPERVISOR] {name} is OFF. Cannot allocate resources.")
            return

        print(f"[HYPERVISOR] Allocating {amount} units to {name} (hypervisor controls resources)")
        module.fill(amount)

    def run_scheduler_cycle(self):
        print("\n[HYPERVISOR] Scheduler cycle starting (this is like a CPU time cycle)\n")

        for name, module in self.modules.items():
            if module.running:
                print(f"[SCHEDULER] Running {name} (this system is getting time to run)")
            else:
                print(f"[SCHEDULER] {name} is OFF — skipped (not active)")

        print("\n[HYPERVISOR] Scheduler cycle complete\n")
