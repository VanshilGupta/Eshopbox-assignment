import time
import threading
import numpy as np

class RateLimiter:
    def __init__(self, limit = 100, interval = 1):
        self.limit = limit 
        self.interval = interval 
        self.requests = np.array([])
        self.lock = threading.Lock()

    def allow_request(self):
        with self.lock:
                now = time.monotonic()
                self.requests = self.requests[self.requests > now - self.interval]
                if self.requests.size < self.limit:
                    np.append(self.requests, now)
                    return True 
                return False 
    

    