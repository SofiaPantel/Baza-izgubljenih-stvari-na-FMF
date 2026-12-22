import sqlite3
baza = "baza.db"

class Uporabnik:
    def __init__(self, uporabnik_id, ime, priimek, email, geslo):
        self.uporabnik_id = uporabnik_id
        self.ime = ime
        self.priimek = priimek
        self.email = email
        self.geslo = geslo

    @staticmethod
    def poisci_vse():
        conn = sqlite3.connect(baza)
        uporabniki = conn.execute("SELECT * FROM uporabnik").fetchall()
        conn.close()
        return [Uporabnik(*u) for u in uporabniki]

    @staticmethod
    def poisci_po_id(id):
        """poišče enega uporabnika po id"""
        conn = sqlite3.connect(baza)
        uporabnik = conn.execute("SELECT * FROM uporabnik WHERE uporabnik_id= ?", (id,)).fetchone()
        conn.close()
        if uporabnik:
            return Uporabnik(*uporabnik)
        else:
            return None

    @staticmethod
    def vstavi(ime, priimek, email, geslo):
        """doda novega uporabnika v bazo"""
        conn = sqlite3.connect(baza)
        conn.execute("INSERT INTO uporabnik (ime, priimek, email, geslo) VALUES (?, ?, ?, ?)", (ime, priimek, email, geslo))
        conn.commit()
        conn.close()

    @staticmethod
    def izbrisi(id):
        """izbriše uporabnika iz baze"""
        conn = sqlite3.connect(baza)
        conn.execute("DELETE FROM uporabnik WHERE uporabnik_id = ?", (id,))
        conn.commit()
        conn.close()

class Kategorija:
    def __init__(self, id, naziv_kategorija):
        self.id = id
        self.naziv_kategorija = naziv_kategorija

    @staticmethod
    def poisci_vse():
        """poišče vse kategorije v bazi"""
        conn = sqlite3.connect(baza)
        kategorije = conn.execute("SELECT * FROM kategorija").fetchall()
        conn.close()

        return [Kategorija(*k) for k in kategorije]


class Lokacija:
    def __init__(self, id, naziv_lokacije, opis_lokacije):
        self.id = id
        self.naziv_lokacije = naziv_lokacije
        self.opis_lokacije = opis_lokacije
class Oglas:
    def __init__(self, id, uporabnik_id, kategorija_id, lokacija_id, naziv, opis, barva, opis_lokacije, datum_dogodka, datum_objave, tip, status, pot_do_fotografije):
        self.id = id
        self.uporabnik_id = uporabnik_id
        self.kategorija_id = kategorija_id
        self.lokacija_id = lokacija_id
        self.naziv = naziv
        self.opis = opis
        self.barva = barva
        self.opis_lokacije = opis_lokacije
        self.datum_dogodka = datum_dogodka
        self.datum_objave = datum_objave
        self.tip = tip
        self.status = status
        self.pot_do_fotografije = pot_do_fotografije