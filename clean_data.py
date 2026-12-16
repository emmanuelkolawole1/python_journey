import csv
models = []
with open("raw_models.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        provider, model_name = row["model_info"].split(", ")
        models.append(
            {"provider": provider, "model": model_name, "cost": float(row["cost"])})

with open("clean_models.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["provider", "model", "cost"])
    writer.writeheader()
    for model in sorted(models, key=lambda model: model["cost"]):
        writer.writerow(model)
