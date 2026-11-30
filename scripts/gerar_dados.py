"""Generates fictitious data for a small pet shop (bath & grooming, pharmacy/store, vet clinic).

Period: 2024-01-01 to 2025-12-31. Output: dados/clinica_pet.xlsx and dados/csv/*.csv
Run: python scripts/gerar_dados.py
"""
import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

random.seed(42)

START = date(2024, 1, 1)
END = date(2025, 12, 31)
ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "dados"

# ---------------------------------------------------------------- catalogs

FIRST_NAMES = ["Ana", "Bruno", "Carla", "Daniel", "Eduarda", "Felipe", "Gabriela", "Henrique", "Isadora",
               "Jorge", "Larissa", "Marcos", "Natália", "Otávio", "Paula", "Rafael", "Sabrina", "Thiago",
               "Vanessa", "William", "Aline", "Caio", "Débora", "Fernanda", "Gustavo", "Juliana", "Leandro",
               "Mariana", "Patrícia", "Renato", "Simone", "Tatiane", "Vinícius", "Beatriz", "Rodrigo", "Camila",
               "Lucas", "Priscila", "Matheus", "Letícia"]
LAST_NAMES = ["Silva", "Santos", "Oliveira", "Souza", "Lima", "Pereira", "Costa", "Ferreira", "Almeida",
              "Ribeiro", "Carvalho", "Gomes", "Martins", "Rocha", "Barbosa", "Mendes", "Araújo", "Cardoso",
              "Teixeira", "Moreira", "Nunes", "Freitas", "Machado", "Campos", "Vieira"]
NEIGHBORHOODS = ["Centro", "Jardim das Flores", "Vila Nova", "Parque Industrial", "Bela Vista",
                 "Santa Cruz", "Jardim América", "Vila Rica"]
PET_NAMES = ["Thor", "Mel", "Luna", "Bob", "Nina", "Fred", "Pipoca", "Bidu", "Lola", "Max", "Mia", "Toby",
             "Amora", "Paçoca", "Bento", "Belinha", "Zeca", "Frida", "Simba", "Meg", "Pandora", "Chico",
             "Kiara", "Rex", "Babi", "Theo", "Lua", "Cookie", "Bolt", "Jade", "Pretinha", "Tom", "Duque",
             "Maya", "Floquinho", "Princesa", "Billy", "Café", "Mingau", "Pantera"]

DOG_BREEDS = {
    "P": ["Shih Tzu", "Shih Tzu", "Yorkshire", "Lhasa Apso", "Maltês", "Pinscher", "Poodle Toy", "Spitz Alemão", "SRD"],
    "M": ["Beagle", "Cocker Spaniel", "Bulldog Francês", "Bulldog Francês", "Border Collie", "SRD", "SRD"],
    "G": ["Golden Retriever", "Labrador", "Labrador", "Pastor Alemão", "Husky Siberiano", "SRD"],
    "GG": ["Rottweiler", "São Bernardo", "Dogue Alemão", "Bernese"],
}
DOG_SIZE_WEIGHTS = {"P": 0.50, "M": 0.25, "G": 0.20, "GG": 0.05}
DOG_WEIGHT_KG = {"P": (2.5, 10), "M": (10, 20), "G": (20, 40), "GG": (40, 70)}
CAT_BREEDS = ["SRD", "SRD", "SRD", "Persa", "Siamês", "Maine Coon"]
ITCHY_BREEDS = {"Shih Tzu", "Bulldog Francês", "Labrador", "Golden Retriever", "Lhasa Apso"}

# (name, base price per size P/M/G/GG)
GROOMING = [
    ("Banho", [60, 75, 95, 120]),
    ("Banho + tosa higiênica", [75, 90, 110, 135]),
    ("Banho + tosa completa", [100, 120, 150, 190]),
    ("Banho + hidratação", [90, 105, 125, 150]),
]
SIZES = ["P", "M", "G", "GG"]
PLAN_DISCOUNT = 0.85

# (name, category, area, species, lab, price, sold_at, needs_prescription)
PRODUCTS = [
    # Vermífugos
    ("Drontal Plus", "Vermífugo", "Parasitas", "Cão", "Elanco", 45, "Loja", "Não"),
    ("Drontal Gatos", "Vermífugo", "Parasitas", "Gato", "Elanco", 38, "Loja", "Não"),
    ("Milbemax C", "Vermífugo", "Parasitas", "Cão", "Elanco", 60, "Loja", "Não"),
    ("Milbemax G", "Vermífugo", "Parasitas", "Gato", "Elanco", 55, "Loja", "Não"),
    ("Endogard", "Vermífugo", "Parasitas", "Cão", "Virbac", 42, "Loja", "Não"),
    ("Vermivet Plus", "Vermífugo", "Parasitas", "Cão", "Biovet", 25, "Loja", "Não"),
    # Antiparasitários
    ("NexGard", "Antiparasitário", "Parasitas", "Cão", "Boehringer Ingelheim", 95, "Loja", "Não"),
    ("NexGard Spectra", "Antiparasitário", "Parasitas", "Cão", "Boehringer Ingelheim", 130, "Loja", "Não"),
    ("Simparic", "Antiparasitário", "Parasitas", "Cão", "Zoetis", 105, "Loja", "Não"),
    ("Credeli", "Antiparasitário", "Parasitas", "Cão", "Elanco", 90, "Loja", "Não"),
    ("Bravecto Cães", "Antiparasitário", "Parasitas", "Cão", "MSD Saúde Animal", 230, "Loja", "Não"),
    ("Bravecto Transdermal Gatos", "Antiparasitário", "Parasitas", "Gato", "MSD Saúde Animal", 220, "Loja", "Não"),
    ("Revolution Gatos", "Antiparasitário", "Parasitas", "Gato", "Zoetis", 85, "Loja", "Não"),
    ("Frontline Plus", "Antiparasitário", "Parasitas", "Ambos", "Boehringer Ingelheim", 75, "Loja", "Não"),
    ("Coleira Seresto", "Antiparasitário", "Parasitas", "Ambos", "Elanco", 280, "Loja", "Não"),
    # Antibióticos
    ("Agemoxi CL 250 mg", "Antibiótico", "Infecção", "Ambos", "Agener União", 95, "Loja", "Sim"),
    ("Synulox 250 mg", "Antibiótico", "Infecção", "Ambos", "Zoetis", 150, "Loja", "Sim"),
    ("Flotril 50 mg", "Antibiótico", "Infecção", "Ambos", "MSD Saúde Animal", 60, "Loja", "Sim"),
    ("Rilexine (cefalexina)", "Antibiótico", "Infecção", "Ambos", "Virbac", 85, "Loja", "Sim"),
    ("Convenia (injetável)", "Antibiótico", "Infecção", "Ambos", "Zoetis", 220, "Clínica", "Sim"),
    # Probióticos
    ("Organew", "Probiótico", "Gastrointestinal", "Ambos", "Vetnil", 42, "Loja", "Não"),
    ("Organnact Probiot Pet", "Probiótico", "Gastrointestinal", "Ambos", "Organnact", 35, "Loja", "Não"),
    ("Bio Canis", "Probiótico", "Gastrointestinal", "Cão", "Ourofino", 40, "Loja", "Não"),
    ("Pbiotics", "Probiótico", "Gastrointestinal", "Ambos", "Mundo Animal", 30, "Loja", "Não"),
    # Anti-inflamatórios
    ("Maxicam", "Anti-inflamatório", "Dor e inflamação", "Ambos", "Ourofino", 45, "Loja", "Sim"),
    ("Previcox", "Anti-inflamatório", "Articular", "Cão", "Boehringer Ingelheim", 140, "Loja", "Sim"),
    ("Carproflan", "Anti-inflamatório", "Articular", "Cão", "Agener União", 85, "Loja", "Sim"),
    ("Onsior", "Anti-inflamatório", "Dor e inflamação", "Ambos", "Elanco", 120, "Loja", "Sim"),
    # Coceira / pele
    ("Apoquel", "Antialérgico", "Dermatologia", "Cão", "Zoetis", 290, "Loja", "Sim"),
    ("Zenrelia", "Antialérgico", "Dermatologia", "Cão", "Elanco", 260, "Loja", "Sim"),
    ("Numelvi", "Antialérgico", "Dermatologia", "Cão", "MSD Saúde Animal", 280, "Loja", "Sim"),
    ("Cytopoint (injetável)", "Anticorpo monoclonal", "Dermatologia", "Cão", "Zoetis", 350, "Clínica", "Sim"),
    # Articular
    ("Librela (injetável)", "Anticorpo monoclonal", "Articular", "Cão", "Zoetis", 420, "Clínica", "Sim"),
    ("Solensia (injetável)", "Anticorpo monoclonal", "Articular", "Gato", "Zoetis", 380, "Clínica", "Sim"),
    ("Condroton 500", "Suplemento", "Articular", "Cão", "Vetnil", 70, "Loja", "Não"),
    # Shampoos
    ("Shampoo Cloresten", "Shampoo", "Dermatologia", "Ambos", "Agener União", 75, "Loja", "Não"),
    ("Shampoo Hexadene", "Shampoo", "Dermatologia", "Ambos", "Virbac", 85, "Loja", "Não"),
    ("Shampoo Allermyl", "Shampoo", "Dermatologia", "Ambos", "Virbac", 90, "Loja", "Não"),
    ("Shampoo Douxo S3 Calm", "Shampoo", "Dermatologia", "Ambos", "Ceva", 120, "Loja", "Não"),
    # Rações
    ("Ração Premier Cães Adultos 15 kg", "Ração", "Nutrição", "Cão", "PremieRpet", 280, "Loja", "Não"),
    ("Ração Golden Cães Adultos 15 kg", "Ração", "Nutrição", "Cão", "PremieRpet", 190, "Loja", "Não"),
    ("Ração Royal Canin Medium Adult 15 kg", "Ração", "Nutrição", "Cão", "Royal Canin", 420, "Loja", "Não"),
    ("Ração Royal Canin Hypoallergenic 10 kg", "Ração", "Dermatologia", "Cão", "Royal Canin", 520, "Loja", "Sim"),
    ("Ração Golden Gatos Castrados 10 kg", "Ração", "Nutrição", "Gato", "PremieRpet", 180, "Loja", "Não"),
    ("Ração Royal Canin Indoor 7,5 kg", "Ração", "Nutrição", "Gato", "Royal Canin", 380, "Loja", "Não"),
    # Vacinas
    ("Vacina V10 Vanguard Plus", "Vacina", "Prevenção", "Cão", "Zoetis", 110, "Clínica", "Sim"),
    ("Vacina antirrábica Nobivac Raiva", "Vacina", "Prevenção", "Ambos", "MSD Saúde Animal", 80, "Clínica", "Sim"),
    ("Vacina gripe canina Nobivac KC", "Vacina", "Prevenção", "Cão", "MSD Saúde Animal", 120, "Clínica", "Sim"),
    ("Vacina leishmaniose Leish-Tec", "Vacina", "Prevenção", "Cão", "Ceva", 200, "Clínica", "Sim"),
    ("Vacina felina Felocell CVR", "Vacina", "Prevenção", "Gato", "Zoetis", 120, "Clínica", "Sim"),
]

CLINIC_SERVICES = [
    ("Consulta", 180),
    ("Retorno", 80),
    ("Vacinação", 40),
    ("Aplicação de medicamento", 40),
    ("Exame de sangue", 120),
    ("Exame de pele (citologia)", 90),
    ("Cirurgia de castração", 950),
]
VETS = ["Bruna", "Pedro", "João"]

# ---------------------------------------------------------------- helpers


def rand_date(a, b):
    return a + timedelta(days=random.randint(0, (b - a).days))


def months():
    d = START
    while d <= END:
        yield d
        d = date(d.year + (d.month == 12), d.month % 12 + 1, 1)


def month_end(m):
    nxt = date(m.year + (m.month == 12), m.month % 12 + 1, 1)
    return nxt - timedelta(days=1)


def is_summer(d):
    return d.month in (12, 1, 2, 3)


def season_factor(d):
    if is_summer(d):
        return 0.8
    if d.month in (6, 7, 8):
        return 1.2
    return 1.0


product_id = {p[0]: i + 1 for i, p in enumerate(PRODUCTS)}
product_price = {p[0]: p[5] for p in PRODUCTS}
service_id = {s[0]: i + 1 for i, s in enumerate(CLINIC_SERVICES)}
service_price = {s[0]: s[1] for s in CLINIC_SERVICES}

# ---------------------------------------------------------------- tutors and animals

tutors, animals = [], []
used_names = set()
for tutor_id in range(1, 431):
    while True:
        name = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
        if name not in used_names:
            used_names.add(name)
            break
    if random.random() < 0.75:
        joined = rand_date(date(2020, 1, 1), date(2023, 12, 31))
    else:
        joined = rand_date(START, date(2025, 10, 31))
    tutors.append({"id_tutor": tutor_id, "nome": name, "bairro": random.choice(NEIGHBORHOODS),
                   "data_cadastro": joined})

    n_animals = random.choices([1, 2, 3], weights=[0.75, 0.20, 0.05])[0]
    for _ in range(n_animals):
        species = "Gato" if random.random() < 0.2 else "Cão"
        if species == "Cão":
            size = random.choices(SIZES, weights=list(DOG_SIZE_WEIGHTS.values()))[0]
            breed = random.choice(DOG_BREEDS[size])
            weight = round(random.uniform(*DOG_WEIGHT_KG[size]), 1)
        else:
            size = "P" if random.random() < 0.8 else "M"
            breed = random.choice(CAT_BREEDS)
            weight = round(random.uniform(3, 5) if size == "P" else random.uniform(5, 8), 1)
        age = random.choices(range(1, 16), weights=[8, 9, 9, 9, 8, 8, 7, 7, 6, 5, 4, 3, 2, 2, 1])[0]
        animals.append({
            "id_animal": len(animals) + 1, "id_tutor": tutor_id, "nome": random.choice(PET_NAMES),
            "especie": species, "raca": breed, "porte": size, "idade_anos": age, "peso_kg": weight,
            # hidden traits that drive behavior (not exported)
            "_joined": joined,
            "_left": rand_date(joined + timedelta(days=120), END)
            if random.random() < 0.12 and joined + timedelta(days=120) < END else None,
        })

for a in animals:
    new_client = a["_joined"] >= START
    if a["especie"] == "Gato":
        a["_grooming"] = random.random() < 0.35
    else:
        a["_grooming"] = random.random() < 0.92
    # clinic does not grow: new clients rarely become clinic clients
    clinic_prob = 0.18 if new_client else 0.32
    a["_clinic"] = random.random() < (clinic_prob if a["_grooming"] else (0.4 if new_client else 0.9))
    # some clinic clients stop coming to the clinic (but keep using bath & store)
    a["_clinic_until"] = rand_date(date(2024, 4, 1), END) if random.random() < 0.25 else END
    a["_plan"] = a["_grooming"] and a["especie"] == "Cão" and random.random() < 0.18
    a["_itchy"] = a["especie"] == "Cão" and random.random() < (0.30 if a["raca"] in ITCHY_BREEDS else 0.06)
    a["_joints"] = a["idade_anos"] >= 8 and (a["porte"] in ("G", "GG") or a["especie"] == "Gato")
    a["_parasite_buyer"] = random.random() < (0.80 if a["_clinic"] else 0.45)
    a["_food_buyer"] = random.random() < 0.35
    a["_vaccine_on_time"] = random.random() < 0.85


def active_range(a):
    first = max(a["_joined"], START)
    last = a["_left"] or END
    return first, last


# ---------------------------------------------------------------- bath & grooming

grooming_services = []
grooming_service_id = {}
for name, prices in GROOMING:
    for size, price in zip(SIZES, prices):
        grooming_service_id[(name, size)] = len(grooming_services) + 1
        grooming_services.append({"id_servico": len(grooming_services) + 1, "servico": name,
                                  "porte": size, "preco": price})

grooming_visits = []
visit_dates_by_animal = {}
for a in animals:
    if not a["_grooming"]:
        continue
    first, last = active_range(a)
    if first > last:
        continue
    plan_every = random.choice([7, 7, 14]) if a["_plan"] else None
    d = first + timedelta(days=random.randint(0, 20))
    dates = []
    while d <= last:
        if a["_itchy"] and random.random() < 0.5:
            service = "Banho + hidratação"
        elif a["especie"] == "Gato":
            service = random.choices(["Banho", "Banho + tosa higiênica"], weights=[0.6, 0.4])[0]
        else:
            service = random.choices([g[0] for g in GROOMING], weights=[0.55, 0.22, 0.13, 0.10])[0]
        sid = grooming_service_id[(service, a["porte"])]
        price = grooming_services[sid - 1]["preco"]
        value = round(price * PLAN_DISCOUNT, 2) if plan_every else price
        grooming_visits.append({"data": d, "id_animal": a["id_animal"], "id_servico": sid,
                                "modalidade": "Plano" if plan_every else "Avulso", "valor": value})
        dates.append(d)
        if plan_every:
            step = plan_every + random.randint(-1, 1)
        else:
            step = int(random.choice([15, 21, 30, 30, 45, 60]) * season_factor(d)) + random.randint(-3, 3)
        d += timedelta(days=max(step, 5))
    visit_dates_by_animal[a["id_animal"]] = dates

grooming_visits.sort(key=lambda r: r["data"])
for i, r in enumerate(grooming_visits, 1):
    r["id_atendimento"] = i

# ---------------------------------------------------------------- clinic

clinic_visits = []


def add_clinic(d, a, service, product=None, vet=None):
    if d > END or d < START:
        return
    if vet is None:
        vet = random.choices(VETS, weights=[0.4, 0.35, 0.25])[0]
    value = service_price[service] + (product_price[product] if product else 0)
    clinic_visits.append({"data": d, "id_animal": a["id_animal"], "id_veterinario": VETS.index(vet) + 1,
                          "id_servico_clinica": service_id[service],
                          "id_produto": product_id[product] if product else None, "valor_total": value})


prescriptions = []  # (date, animal, product) -> become store sales

for a in animals:
    if not a["_clinic"]:
        continue
    first, last = active_range(a)
    last = min(last, a["_clinic_until"])
    if first > last:
        continue
    # yearly vaccines
    anniversary = date(START.year, a["_joined"].month, min(a["_joined"].day, 28))
    for year in (2024, 2025):
        d = anniversary.replace(year=year)
        if not a["_vaccine_on_time"]:
            if random.random() < 0.5:
                continue
            d += timedelta(days=random.randint(60, 180))
        d += timedelta(days=random.randint(-15, 15))
        if not (first <= d <= last):
            continue
        if a["especie"] == "Cão":
            add_clinic(d, a, "Vacinação", "Vacina V10 Vanguard Plus")
            add_clinic(d, a, "Vacinação", "Vacina antirrábica Nobivac Raiva")
            if random.random() < 0.35:
                add_clinic(d, a, "Vacinação", "Vacina gripe canina Nobivac KC")
            if random.random() < 0.10:
                add_clinic(d, a, "Vacinação", "Vacina leishmaniose Leish-Tec")
        else:
            add_clinic(d, a, "Vacinação", "Vacina felina Felocell CVR")
            add_clinic(d, a, "Vacinação", "Vacina antirrábica Nobivac Raiva")
    # consultations
    n_consults = random.choices([0, 1, 2, 3, 4], weights=[0.15, 0.30, 0.30, 0.15, 0.10])[0] * 2
    for _ in range(n_consults):
        d = rand_date(first, last)
        vet = "Bruna" if a["_itchy"] else None
        add_clinic(d, a, "Consulta", vet=vet)
        if random.random() < 0.3:
            add_clinic(d, a, "Exame de pele (citologia)" if a["_itchy"] else "Exame de sangue", vet=vet)
        if random.random() < 0.3:
            add_clinic(d + timedelta(days=random.randint(7, 15)), a, "Retorno", vet=vet)
        if random.random() < 0.45:
            options = ["Agemoxi CL 250 mg", "Synulox 250 mg", "Flotril 50 mg", "Rilexine (cefalexina)",
                       "Maxicam", "Onsior", "Organew", "Pbiotics"]
            prescriptions.append((d + timedelta(days=random.randint(0, 2)), a, random.choice(options)))
        if random.random() < 0.05:
            add_clinic(d, a, "Aplicação de medicamento", "Convenia (injetável)")
    # itchy dogs at the clinic: only some get Cytopoint
    if a["_itchy"] and random.random() < 0.35:
        d = first + timedelta(days=random.randint(0, 60))
        while d <= last:
            add_clinic(d, a, "Aplicação de medicamento", "Cytopoint (injetável)", vet="Bruna")
            d += timedelta(days=random.randint(28, 56))
    # older animals with joint pain: only some get Librela/Solensia
    if a["_joints"] and random.random() < 0.4:
        product = "Librela (injetável)" if a["especie"] == "Cão" else "Solensia (injetável)"
        d = first + timedelta(days=random.randint(0, 60))
        while d <= last:
            add_clinic(d, a, "Aplicação de medicamento", product)
            d += timedelta(days=random.randint(28, 35))
    if a["idade_anos"] <= 2 and random.random() < 0.15:
        add_clinic(rand_date(first, last), a, "Cirurgia de castração", vet=random.choice(["Pedro", "João"]))

clinic_visits.sort(key=lambda r: r["data"])
for i, r in enumerate(clinic_visits, 1):
    r["id_atendimento"] = i

# ---------------------------------------------------------------- store sales

DOG_PARASITE = ["NexGard", "NexGard", "Simparic", "Simparic", "Credeli", "NexGard Spectra", "Bravecto Cães",
                "Frontline Plus", "Coleira Seresto"]
CAT_PARASITE = ["Revolution Gatos", "Bravecto Transdermal Gatos", "Frontline Plus", "Coleira Seresto"]
PARASITE_EVERY = {"Bravecto Cães": 3, "Bravecto Transdermal Gatos": 3, "Coleira Seresto": 8}

for a in animals:
    if a["especie"] == "Cão":
        a["_parasite_product"] = random.choice(DOG_PARASITE)
        a["_dewormer"] = random.choice(["Drontal Plus", "Milbemax C", "Endogard", "Vermivet Plus"])
        a["_food"] = random.choice(["Ração Premier Cães Adultos 15 kg", "Ração Golden Cães Adultos 15 kg",
                                    "Ração Royal Canin Medium Adult 15 kg"])
        a["_itch_pill"] = random.choice(["Apoquel", "Apoquel", "Zenrelia", "Numelvi"])
    else:
        a["_parasite_product"] = random.choice(CAT_PARASITE)
        a["_dewormer"] = random.choice(["Drontal Gatos", "Milbemax G"])
        a["_food"] = random.choice(["Ração Golden Gatos Castrados 10 kg", "Ração Royal Canin Indoor 7,5 kg"])
    a["_dewormer_buyer"] = random.random() < 0.45
    a["_shampoo"] = random.choice(["Shampoo Cloresten", "Shampoo Hexadene", "Shampoo Allermyl",
                                   "Shampoo Douxo S3 Calm"])

items_by_trip = {}  # (date, animal_id) -> list of product names


def add_item(d, a, product):
    if START <= d <= END:
        items_by_trip.setdefault((d, a["id_animal"]), []).append(product)


for d, a, product in prescriptions:
    add_item(d, a, product)

for m in months():
    m_end = month_end(m)
    month_index = (m.year - START.year) * 12 + m.month - 1
    for a in animals:
        first, last = active_range(a)
        if last < m or first > m_end:
            continue
        visits = [v for v in visit_dates_by_animal.get(a["id_animal"], []) if m <= v <= m_end]
        trip = random.choice(visits) if visits else rand_date(max(m, first), min(m_end, last))
        wanted = []
        if a["_parasite_buyer"]:
            every = PARASITE_EVERY.get(a["_parasite_product"], 1)
            if month_index % every == a["id_animal"] % every:
                if random.random() < (0.9 if is_summer(m) else 0.7):
                    wanted.append(a["_parasite_product"])
        if a["_dewormer_buyer"] and month_index % 4 == a["id_animal"] % 4:
            wanted.append(a["_dewormer"])
        if a["_food_buyer"] and random.random() < 0.85:
            wanted.append("Ração Royal Canin Hypoallergenic 10 kg" if a["_itchy"] and random.random() < 0.3
                          else a["_food"])
        if a["_itchy"]:
            if random.random() < 0.7:
                wanted.append(a["_itch_pill"])
            if random.random() < 0.5:
                wanted.append(a["_shampoo"])
        elif random.random() < 0.04:
            wanted.append(a["_shampoo"])
        if a["_joints"] and a["especie"] == "Cão":
            if random.random() < 0.5:
                wanted.append("Condroton 500")
            if random.random() < 0.15:
                wanted.append(random.choice(["Previcox", "Carproflan"]))
        if random.random() < 0.03:
            wanted.append(random.choice(["Organew", "Organnact Probiot Pet", "Pbiotics", "Bio Canis"
                                         if a["especie"] == "Cão" else "Organew"]))
        if random.random() < 0.015:  # prescribed by a vet from another clinic
            wanted.append(random.choice(["Agemoxi CL 250 mg", "Synulox 250 mg", "Maxicam", "Onsior"]))
        for p in wanted:
            add_item(trip, a, p)

sales, sale_items = [], []
for (d, animal_id), products in sorted(items_by_trip.items()):
    a = animals[animal_id - 1]
    sale_id = len(sales) + 1
    sales.append({"id_venda": sale_id, "data": d, "id_tutor": a["id_tutor"], "id_animal": animal_id})
    for p in products:
        sale_items.append({"id_venda": sale_id, "id_produto": product_id[p], "quantidade": 1,
                           "valor_unitario": product_price[p]})

# walk-in customers without registration
walk_in_products = ["Ração Golden Cães Adultos 15 kg", "Ração Golden Gatos Castrados 10 kg", "Drontal Plus",
                    "Vermivet Plus", "Frontline Plus", "Shampoo Cloresten", "Organew", "NexGard"]
for m in months():
    for _ in range(random.randint(25, 40)):
        sale_id = len(sales) + 1
        sales.append({"id_venda": sale_id, "data": rand_date(m, month_end(m)), "id_tutor": None,
                      "id_animal": None})
        p = random.choice(walk_in_products)
        sale_items.append({"id_venda": sale_id, "id_produto": product_id[p],
                           "quantidade": random.choice([1, 1, 1, 2]), "valor_unitario": product_price[p]})

# renumber sales by date
sales.sort(key=lambda s: (s["data"], s["id_venda"]))
new_id = {s["id_venda"]: i for i, s in enumerate(sales, 1)}
for s in sales:
    s["id_venda"] = new_id[s["id_venda"]]
for it in sale_items:
    it["id_venda"] = new_id[it["id_venda"]]
sale_items.sort(key=lambda x: x["id_venda"])
for i, it in enumerate(sale_items, 1):
    it["id_item"] = i

# ---------------------------------------------------------------- export

tables = {
    "tutores": pd.DataFrame(tutors),
    "animais": pd.DataFrame(animals)[["id_animal", "id_tutor", "nome", "especie", "raca", "porte",
                                      "idade_anos", "peso_kg"]],
    "servicos_banho_tosa": pd.DataFrame(grooming_services),
    "atendimentos_banho_tosa": pd.DataFrame(grooming_visits)[["id_atendimento", "data", "id_animal",
                                                              "id_servico", "modalidade", "valor"]],
    "produtos": pd.DataFrame(
        [dict(id_produto=i + 1, nome=p[0], categoria=p[1], area=p[2], especie=p[3], laboratorio=p[4],
              preco=p[5], local_venda=p[6], precisa_receita=p[7]) for i, p in enumerate(PRODUCTS)]),
    "vendas": pd.DataFrame(sales).astype({"id_tutor": "Int64", "id_animal": "Int64"}),
    "itens_venda": pd.DataFrame(sale_items)[["id_item", "id_venda", "id_produto", "quantidade",
                                             "valor_unitario"]],
    "veterinarios": pd.DataFrame([{"id_veterinario": i + 1, "nome": n} for i, n in enumerate(VETS)]),
    "servicos_clinica": pd.DataFrame([{"id_servico_clinica": i + 1, "servico": s, "preco": p}
                                      for i, (s, p) in enumerate(CLINIC_SERVICES)]),
    "atendimentos_clinica": pd.DataFrame(clinic_visits)[["id_atendimento", "data", "id_animal",
                                                         "id_veterinario", "id_servico_clinica",
                                                         "id_produto", "valor_total"]]
    .astype({"id_produto": "Int64"}),
}



def save(tables_to_save, folder):
    (folder / "csv").mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(folder / "clinica_pet.xlsx") as writer:
        for name, df in tables_to_save.items():
            df.to_excel(writer, sheet_name=name, index=False)
            df.to_csv(folder / "csv" / f"{name}.csv", index=False, encoding="utf-8")


save(tables, OUT_DIR / "limpo")

# ---------------------------------------------------------------- dirty copy (for data cleaning practice)
# Spoiler: this block lists every problem planted in dados/bruto.

dirty = {name: df.copy().astype(object) for name, df in tables.items()}


def mess(df, column, fraction, fn):
    idx = df.sample(frac=fraction, random_state=random.randint(0, 10**6)).index
    df.loc[idx, column] = df.loc[idx, column].map(fn)


def add_duplicates(df, n):
    return pd.concat([df, df.sample(n, random_state=random.randint(0, 10**6))]).sort_index()


d = dirty["tutores"]
mess(d, "nome", 0.05, lambda v: random.choice([v.upper(), v.lower(), f"  {v} "]))
mess(d, "bairro", 0.04, lambda v: v.upper())
dirty["tutores"] = add_duplicates(d, 6)

d = dirty["animais"]
mess(d, "especie", 0.08, lambda v: random.choice(["cão", "CÃO", "Cachorro", "Canino"] if v == "Cão"
                                                 else ["gato", "GATO", "Felino"]))
mess(d, "raca", 0.05, lambda v: random.choice([v.lower(), f"{v} ", v.upper()]))
mess(d, "porte", 0.05, lambda v: {"P": "Pequeno", "M": "médio", "G": "Grande", "GG": "gigante"}[v])
mess(d, "peso_kg", 0.03, lambda v: None)
mess(d, "peso_kg", 0.03, lambda v: str(v).replace(".", ","))
mess(d, "idade_anos", 0.005, lambda v: random.choice([-1, 99]))

d = dirty["produtos"]
mess(d, "nome", 0.08, lambda v: f" {v}  ")
mess(d, "categoria", 0.06, lambda v: v.lower().replace("á", "a").replace("ó", "o"))

d = dirty["atendimentos_banho_tosa"]
mess(d, "data", 0.03, lambda v: v.strftime("%d/%m/%Y"))
mess(d, "modalidade", 0.04, lambda v: v.upper())
mess(d, "valor", 0.01, lambda v: None)
dirty["atendimentos_banho_tosa"] = add_duplicates(d, 12)

d = dirty["atendimentos_clinica"]
mess(d, "data", 0.02, lambda v: v.strftime("%d/%m/%Y"))
mess(d, "id_veterinario", 0.01, lambda v: None)
dirty["atendimentos_clinica"] = add_duplicates(d, 5)

d = dirty["itens_venda"]
mess(d, "quantidade", 0.003, lambda v: 0)
mess(d, "valor_unitario", 0.003, lambda v: -v)
dirty["itens_venda"] = add_duplicates(d, 10)

save(dirty, OUT_DIR / "bruto")

for name, df in tables.items():
    print(f"{name:25} {len(df):6} linhas (limpo) {len(dirty[name]):6} linhas (bruto)")
