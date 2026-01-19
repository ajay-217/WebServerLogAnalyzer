import time

class LogSession:
    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        self.start_time = time.time()
        print("🔍 Log analysis started")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        end_time = time.time()
        print(f"✅ Log analysis finished in {end_time - self.start_time:.2f} seconds")

        if exc_type:
            print("❌ Error occurred during analysis")
            return False
        return True
