import logging
import json
import uuid
import time
from datetime import datetime

# Configure basic logging
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger("MemoHeart")

class Observability:
    def __init__(self):
        self.trace_id = str(uuid.uuid4())
        self.metrics = {}
        self.logs = []

    def start_trace(self):
        self.trace_id = str(uuid.uuid4())
        self.log("system", "Trace started", {"trace_id": self.trace_id})

    def log(self, component, message, data=None):
        entry = {
            "timestamp": datetime.now().isoformat(),
            "trace_id": self.trace_id,
            "component": component,
            "message": message,
            "data": data or {}
        }
        self.logs.append(entry)
        # In a real system, this would go to Cloud Logging
        logger.info(json.dumps(entry))

    def increment_metric(self, metric_name, value=1):
        if metric_name not in self.metrics:
            self.metrics[metric_name] = 0
        self.metrics[metric_name] += value

    def get_metrics(self):
        return self.metrics

# Global instance for simplicity in this prototype
obs = Observability()
