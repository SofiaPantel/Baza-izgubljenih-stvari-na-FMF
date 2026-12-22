from model import Uporabnik
uporabniki = Uporabnik.poisci_vse()

for u in uporabniki:
    print(u.ime, u.priimek)
