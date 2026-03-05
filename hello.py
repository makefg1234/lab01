import datetime
import sys


imie = "Vladyslav Kutsaienko" 


aktualna_data = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
wersja_pythona = sys.version

print(f"Cześć, jestem {imie}!")
print(f"Aktualna data i godzina: {aktualna_data}")
print(f"Wersja Pythona: {wersja_pythona}")