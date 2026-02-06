import time
class PluginLogger:
    def __init__(self, name="Plugin"): self.name = name
    def info(self, msg): print(f"[{time.strftime('%H:%M:%S')}] ℹ️  {self.name}: {msg}")
    def warning(self, msg): print(f"[{time.strftime('%H:%M:%S')}] ⚠️  {self.name}: {msg}")
    def error(self, msg): print(f"[{time.strftime('%H:%M:%S')}] ❌ {self.name}: {msg}")
