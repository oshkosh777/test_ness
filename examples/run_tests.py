import threading

from Ammeters.Circutor_Ammeter import CircutorAmmeter
from Ammeters.Entes_Ammeter import EntesAmmeter
from Ammeters.Greenlee_Ammeter import GreenleeAmmeter
from src.testing.test_framework import AmmeterTestFramework
from src.utils.config import load_config, validate_config


def run_greenlee_emulator(port):
    greenlee = GreenleeAmmeter(port)
    greenlee.start_server()


def run_entes_emulator(port):
    entes = EntesAmmeter(port)
    entes.start_server()


def run_circutor_emulator(port):
    circutor = CircutorAmmeter(port)
    circutor.start_server()

def main():
    config = load_config("config/test_config.yaml")
    if validate_config(config):
        # יצירת מסגרת הבדיקות
        results = {}
        print(config)
        for ammeter_type in config['ammeters']:
            print(f"Testing {ammeter_type} ammeter...")
            framework = AmmeterTestFramework(config)
            match ammeter_type :
                case "GreenleeAmmeter":
                    threading.Thread(target=run_greenlee_emulator, args=(config['ammeters'][ammeter_type]['port'],), daemon=True).start()
                case "EntesAmmeter":
                    threading.Thread(target=run_entes_emulator, args=(config['ammeters'][ammeter_type]['port'],),daemon=True).start()
                case "CircutorAmmeter":
                    threading.Thread(target=run_circutor_emulator, args=(config['ammeters'][ammeter_type]['port'],),daemon=True).start()
                case _:
                    raise ValueError("Wrong ammeter type")
            results[ammeter_type] = framework.run_test(ammeter_type)

        # השוואת תוצאות
        for ammeter_type, result in results.items():
            print(f"\nResults for {ammeter_type}:")
            print(f"Mean current: {result['analysis']['mean']:.3f} A")
            print(f"Standard deviation: {result['analysis']['std_dev']:.3f} A")

if __name__ == "__main__":
    main() 