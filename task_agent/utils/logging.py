import json
import logging
import os
from datetime import datetime

class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_entry = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
        }
        if record.exc_info:
            log_entry["exception"] = self.formatException(record.exc_info)
        
        # Basic redaction for secrets (look for keys like 'api_key', 'token')
        if "api_key" in log_entry["message"].lower() or "sk-" in log_entry["message"]:
             log_entry["message"] = "[REDACTED]"
             
        return json.dumps(log_entry)

def setup_logging():
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    
    # File handler for JSON logs
    log_file = os.path.join(os.getcwd(), "agent_audit.log")
    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(JsonFormatter())
    logger.addHandler(file_handler)
    
    return logger
