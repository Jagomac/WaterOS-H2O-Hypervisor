class Tank:
    def __init__(self, capacity):
        self.capacity = capacity
        self.current = 0
        self.running = False

    def start(self):
        self.running = True
        print("[TANK] System online.")

    def fill(self, amount):
        self.current += amount
        if self.current > self.capacity:
            self.current = self.capacity
        print(f"[TANK] Filled to {self.current}/{self.capacity}")

    def status(self):
        percent = int((self.current / self.capacity) * 10)
        bar = "█" * percent + "░" * (10 - percent)

        state = "RUNNING" if self.running else "STOPPED"

        return f"[{bar}] {self.current}/{self.capacity} ({state})"
