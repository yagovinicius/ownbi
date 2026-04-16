# ownbi 🚀

**Português:** Orquestrador de dados e pipelines para geração automatizada de BI. Transforma datasets brutos em dashboards interativos de forma escalável e modular.
**English:** Data orchestrator and pipeline engine for automated BI generation. Scalable and modular tool to transform raw datasets into interactive dashboards.

---

## 🎯 Objetivo / Goal

**PT-BR:** O `ownbi` visa automatizar o fluxo de ingestão e tratamento de dados, permitindo que qualquer arquivo bruto seja validado, processado e disponibilizado para visualização em tempo recorde, seguindo princípios de arquitetura limpa.

**EN:** `ownbi` aims to automate the data ingestion and processing flow, ensuring any raw file is validated, processed, and ready for visualization in record time, following clean architecture principles.

---

## 🚀 Fases do Projeto / Project Phases

### Fase 1: Ingestão de Dados (Data Ingestion) - ✅ Concluído
- [x] **DataLoader:** Validação de extensões (.csv, .xlsx, .json, .parquet).
- [x] **Segurança:** Limite de tamanho de arquivos (50MB) e prevenção de arquivos vazios.
- [x] **Qualidade:** 100% de cobertura de testes unitários.

### Fase 2: Orquestração (Orchestration) - 🏗️ Em andamento
- [ ] **DataPipe:** Classe mestre para gerenciar o fluxo entre entrada e saída.
- [ ] **Transformação:** Padronização de tipos de dados via Pandas/Polars.

### Fase 3: Persistência e API (Storage & API) - 📅 Planejado
- [ ] **Database:** Integração com PostgreSQL e Supabase.
- [ ] **Repository Pattern:** CRUD completo para metadados e usuários.

### Fase 4: Interface (Frontend) - 📅 Planejado
- [ ] **Dashboard:** Visualização dinâmica com Streamlit.

---

## 🛠️ Tecnologias / Tech Stack

* **Language:** Python 3.11+
* **Package Manager:** Poetry
* **Testing:** Pytest & Pytest-cov
* **Architecture:** Clean Architecture & Domain-Driven Design (DDD) principles

---

## 📈 Status Atual / Current Status

**PT-BR:** Atualmente, o projeto possui o módulo de ingestão totalmente blindado e testado. A estrutura de pastas segue o padrão `src/` para garantir escalabilidade industrial.

**EN:** Currently, the ingestion module is fully secured and tested. The folder structure follows the `src/` pattern to ensure industrial-grade scalability.

---

## 💻 Como Executar / How to Run

```bash
# Instalar dependências / Install dependencies
poetry install

# Executar testes / Run tests
pytest