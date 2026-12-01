class logger:
    log_severity = {"N": "\033[92m", "W": "\033[93m", "E": "\033[91m"}
    reset = "\033[0m"

    def __init__(self):
        print("Logger initialized")

    def log(self, message, sev):
        if sev in self.log_severity.keys():
            print(self.log_severity[sev], message, self.reset, sep="")
        else:
            print(message)
