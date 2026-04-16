import json
import random
from faker import Faker
import pandas as pd

fake = Faker(locale='pt_BR')

# Wallsmart
catalogo = [
    {"item": "Pacote de Pão de Forma Tradicional", "categoria": "Padaria", "valor": 8.50},
    {"item": "Bolo de Chocolate (Unidade)", "categoria": "Padaria", "valor": 25.00},
    {"item": "Macarrão Espaguete 500g", "categoria": "Mercearia", "valor": 4.99},
    {"item": "Azeite de Oliva Extra Virgem 500ml", "categoria": "Mercearia", "valor": 34.90},
    {"item": "Café Torrado a Vácuo 500g", "categoria": "Mercearia", "valor": 18.90},
    {"item": "Biscoito Recheado Chocolate 130g", "categoria": "Mercearia", "valor": 2.99},
    {"item": "Cerveja Pilsen Lata 350ml", "categoria": "Bebidas", "valor": 4.50},
    {"item": "Suco de Uva Integral Garrafa 1L", "categoria": "Bebidas", "valor": 14.90},
    {"item": "Refrigerante Cola 2L", "categoria": "Bebidas", "valor": 8.99},
    {"item": "Detergente Líquido Neutro 500ml", "categoria": "Limpeza", "valor": 2.99},
    {"item": "Amaciante Roupas 2L", "categoria": "Limpeza", "valor": 12.50},
    {"item": "Creme Dental Menta 90g", "categoria": "Higiene", "valor": 3.50},
    {"item": "Sabonete em Barra 90g", "categoria": "Higiene", "valor": 1.99}
]

dados = []

for _ in range(491):
    produto = random.choice(catalogo)
    
    email = fake.ascii_email() if random.random() > 0.3 else None

    registro = {
        'name': fake.name(),
        'date_of_birth': str(fake.date_of_birth(minimum_age=18, maximum_age=67)),
        'email': email,
        'item': produto["item"],
        'categoria': produto["categoria"],
        'valor': produto["valor"],
        'data_compra': str(fake.date_time_between(start_date='-1y'))
    }
    dados.append(registro)

df = pd.DataFrame(dados)
df.to_parquet('./tests/storage_test/mercado.parquet', engine='pyarrow', compression='snappy')

with open('./tests/storage_test/mercado.json', 'w', encoding='utf-8') as f:
    dt = json.dump(dados, f, ensure_ascii=False, indent=4)
