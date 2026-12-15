import time


class Timer:
    def __init__(self):
        self.start_time = time.time()

    def get_time(self) -> float:
        return time.time() - self.start_time
    
    def reset(self):
        self.start_time = time.time()

    def is_best_time(self, current_best_time : float) -> bool:
        return self.get_time() < current_best_time