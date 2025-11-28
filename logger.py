import datetime

class Logger:
    def log(self, message):
        time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{time}] {message}"

        print(log_entry)

        with open("ids_log.txt", "a", encoding="utf-8") as f:
            f.write(log_entry + "\n")
