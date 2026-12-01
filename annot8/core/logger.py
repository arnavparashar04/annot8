class Logger:
    log_severity = {"N": "\033[92m", "W": "\033[93m", "E": "\033[91m"}
    reset = "\033[0m"

    def __init__(self):
        print("Logger initialized")

    @classmethod
    def log(cls, message, sev):
        if sev in cls.log_severity.keys():
            print(cls.log_severity[sev], message, cls.reset, sep="")
        else:
            print(message)


logger = Logger
