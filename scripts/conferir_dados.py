"""Checks that the clean data (answer key) is consistent and contains the planted patterns.
Run: python scripts/conferir_dados.py
"""
from pathlib import Path

import pandas as pd

CSV = Path(__file__).resolve().parent.parent / "dados" / "limpo" / "csv"
t = {f.stem: pd.read_csv(f) for f in CSV.glob("*.csv")}
for name in ("atendimentos_banho_tosa", "atendimentos_clinica", "vendas"):
    t[name]["data"] = pd.to_datetime(t[name]["data"])

failures = []


def check(description, ok, detail=""):
    print(f"[{'OK' if ok else 'FALHOU'}] {description} {detail}")
    if not ok:
        failures.append(description)


def fk(child, column, parent, parent_column):
    values = t[child][column].dropna()
    check(f"{child}.{column} existe em {parent}", values.isin(t[parent][parent_column]).all())


fk("animais", "id_tutor", "tutores", "id_tutor")
fk("atendimentos_banho_tosa", "id_animal", "animais", "id_animal")
fk("atendimentos_banho_tosa", "id_servico", "servicos_banho_tosa", "id_servico")
fk("atendimentos_clinica", "id_animal", "animais", "id_animal")
fk("atendimentos_clinica", "id_veterinario", "veterinarios", "id_veterinario")
fk("atendimentos_clinica", "id_servico_clinica", "servicos_clinica", "id_servico_clinica")
fk("atendimentos_clinica", "id_produto", "produtos", "id_produto")
fk("vendas", "id_tutor", "tutores", "id_tutor")
fk("vendas", "id_animal", "animais", "id_animal")
fk("itens_venda", "id_venda", "vendas", "id_venda")
fk("itens_venda", "id_produto", "produtos", "id_produto")

bt = t["atendimentos_banho_tosa"]
per_month = bt.groupby(bt["data"].dt.to_period("M"))["id_animal"].nunique()
check("Banho e tosa: entre 250 e 380 animais por mês (média)", 250 <= per_month.mean() <= 380,
      f"-> média {per_month.mean():.0f}, mín {per_month.min()}, máx {per_month.max()}")

bt_year = bt.groupby(bt["data"].dt.year)["valor"].sum()
cl = t["atendimentos_clinica"]
cl_year = cl.groupby(cl["data"].dt.year)["valor_total"].sum()
bt_growth = bt_year[2025] / bt_year[2024] - 1
cl_growth = cl_year[2025] / cl_year[2024] - 1
check("Banho e tosa cresce mais que a clínica de 2024 para 2025", bt_growth > cl_growth,
      f"-> banho {bt_growth:+.1%}, clínica {cl_growth:+.1%}")

grooming_animals = set(bt["id_animal"])
clinic_animals = set(cl["id_animal"])
share = len(grooming_animals & clinic_animals) / len(grooming_animals)
check("Menos da metade dos animais do banho usa a clínica", share < 0.5, f"-> {share:.0%}")

prod = t["produtos"].set_index("id_produto")
items = t["itens_venda"].merge(t["vendas"], on="id_venda")
items["categoria"] = items["id_produto"].map(prod["categoria"])
itch_pills = items[items["categoria"] == "Antialérgico"]["id_animal"].dropna().astype(int)
itch_without_consult = set(itch_pills) - set(cl[cl["id_servico_clinica"] == 1]["id_animal"])
check("Existem cães comprando remédio de coceira sem consulta na clínica", len(itch_without_consult) > 0,
      f"-> {len(itch_without_consult)} de {itch_pills.nunique()}")

parasite_buyers = set(items[items["categoria"] == "Antiparasitário"]["id_animal"].dropna().astype(int))
no_parasite = grooming_animals - parasite_buyers
check("Existem animais do banho que nunca compraram antiparasitário", len(no_parasite) > 0,
      f"-> {len(no_parasite)} de {len(grooming_animals)}")

vaccinated = set(cl[cl["id_servico_clinica"] == 3]["id_animal"])
check("Existem animais do banho sem nenhuma vacina na clínica", len(grooming_animals - vaccinated) > 0,
      f"-> {len(grooming_animals - vaccinated)} de {len(grooming_animals)}")

an = t["animais"]
print("\nResumo")
print("Animais por espécie:", an["especie"].value_counts().to_dict())
bt_species = bt.merge(an, on="id_animal").drop_duplicates("id_animal")["especie"].value_counts().to_dict()
print("Animais do banho e tosa por espécie:", bt_species)
print("Banho e tosa por modalidade (atendimentos):", bt["modalidade"].value_counts().to_dict())
print("Clínica: atendimentos por ano:", cl.groupby(cl["data"].dt.year).size().to_dict())
print("Faturamento banho e tosa por ano:", bt_year.round(2).to_dict())
print("Faturamento clínica por ano:", cl_year.round(2).to_dict())

print(f"\n{len(failures)} falha(s)")
raise SystemExit(1 if failures else 0)
