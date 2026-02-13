import csv
def load_commands(csv_path):
    commands = []
    with open(csv_path,'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            commands.append(row)
    return commands