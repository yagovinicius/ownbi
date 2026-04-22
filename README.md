# ownbi 🚀

**PT-BR:** Orquestrador de dados e pipelines para geração automatizada de BI. Transforma datasets brutos em dashboards interativos de forma escalável e modular.

**EN:** Data orchestrator and pipeline engine for automated BI generation. Scalable and modular tool to transform raw datasets into interactive dashboards.

---

## 🎯 Objetivo / Goal

**PT-BR:** O `ownbi` visa automatizar o fluxo de ingestão e tratamento de dados, permitindo que qualquer arquivo bruto seja validado, processado e disponibilizado para visualização em tempo recorde, seguindo rigorosamente princípios de arquitetura limpa.

**EN:** `ownbi` aims to automate the data ingestion and processing flow, ensuring any raw file is validated, processed, and ready for visualization in record time, strictly following clean architecture principles.

---

## 🏗️ Arquitetura e Padrões / Architecture & Design Patterns

**PT-BR:** O projeto foi construído com foco em escalabilidade e baixo acoplamento, utilizando conceitos robustos de Engenharia de Software. A orquestração é dividida da seguinte forma:
1. **O Contrato (`BaseLoader`):** Garante que toda fonte de dados saiba extrair e entregar o pacote final (via Encapsulamento e Tipagem Fluente `Self`).
2. **A Fábrica (`LoaderFactory`):** Centraliza a criação de extratores baseados no tipo da fonte, isolando a complexidade de instanciação e aplicando *Fail Fast* para erros.
3. **O Orquestrador (`DataPipe`):** Gerencia o fluxo cegamente através de Injeção de Dependência (Dependency Injection), sem saber a origem real dos dados.

**EN:** The project was built focusing on scalability and low coupling, using robust Software Engineering concepts. Orchestration is divided as follows:
1. **The Contract (`BaseLoader`):** Ensures every data source knows how to extract and deliver the final package (via Encapsulation and Fluent Typing `Self`).
2. **The Factory (`LoaderFactory`):** Centralizes the creation of extractors, isolating instantiation complexity and applying *Fail Fast* for errors.
3. **The Orchestrator (`DataPipe`):** Blindly manages the flow through Dependency Injection, without knowing the actual origin of the data.

### 🚀 Como Usar / How to Use

**PT-BR:** Graças ao desacoplamento, a ingestão de dados ocorre de forma limpa:

**EN:** Thanks to decoupling, data ingestion happens cleanly:

```python
from ownbi.input import LoaderFactory
from ownbi.pipeline import DataPipe

# PT: 1. Defina os parâmetros da sua fonte | EN: 1. Define your source parameters
config = {'file_path': 'data/sales.csv'}

# PT: 2. A Fábrica recruta o Loader | EN: 2. The Factory recruits the Loader
my_loader = LoaderFactory.create(source_type='file', **config)

# PT: 3. Injete o Loader no Pipe | EN: 3. Inject the Loader into the Pipe
pipe = DataPipe(loader=my_loader)
raw_df = pipe.load()

print(raw_df.head())