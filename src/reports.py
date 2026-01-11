import csv
import time
import os

class Reporter:
    def __init__(self, filename="codebow_audit.csv"):
        self.filename = filename
        # Створюємо файл з заголовками, якщо його немає
        if not os.path.exists(self.filename):
            with open(self.filename, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["Timestamp", "Port", "Process", "Action"])

    def log_event(self, port, process_name):
        with open(self.filename, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([time.strftime("%Y-%m-%d %H:%M:%S"), port, process_name, "TERMINATED"])