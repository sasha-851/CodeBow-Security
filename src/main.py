import sys
from logic import SecurityCore
from gui import AntivirusGUI
from reports import Reporter

def main():
    try:
        core = SecurityCore()
        reporter = Reporter()
        app = AntivirusGUI(core, reporter)
        app.mainloop()
    except Exception as e:
        print(f"Критична помилка: {e}")

if __name__ == "__main__":
    main()