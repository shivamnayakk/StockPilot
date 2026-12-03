# StockPilot

### Inventory Management System

A modular, maintainable inventory management application built with Python,
focusing on object-oriented design, SOLID principles, clean architecture, and
software engineering best practices.

## Overview

StockPilot is an inventory management application designed to simplify product
and stock operations.

The system aims to provide a structured way to manage products, track stock
levels, handle inventory operations, and calculate inventory valuation.

This project is a practical software engineering exercise emphasizing
maintainability, testability, extensibility, and clean code. The architecture
is scaffolded; the application features are not implemented yet.

## Core Features

- [ ] Product management (Create, Read, Update, Delete)
- [ ] Inventory and stock tracking
- [ ] Stock addition and reduction
- [ ] Low-stock monitoring
- [ ] Inventory valuation
- [ ] Supplier management
- [ ] Purchase and sales order management
- [ ] Input validation and custom exception handling
- [ ] Persistent data storage

Features will be marked complete as they are implemented and tested.

## Engineering Principles

StockPilot aims to follow these engineering practices:

- **SOLID principles** — Single Responsibility, Open/Closed, Liskov
  Substitution, Interface Segregation, and Dependency Inversion.
- **Clean Architecture** — Separation of domain, application, infrastructure,
  and presentation layers.
- **DRY** — Avoid unnecessary duplication.
- **KISS** — Keep implementations simple and understandable.
- **Dependency Injection** — Reduce tight coupling between components.
- **Composition over Inheritance** — Prefer flexible object relationships
  where appropriate.

## Design Patterns

Patterns will be introduced when they solve actual design problems:

- Repository
- Factory
- Strategy
- Dependency Injection
- Observer (for stock notifications, if required)

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python | Core application |
| OOP | Domain modelling |
| Pytest | Automated testing |
| Git & GitHub | Version control |
| JSON | Initial data persistence |
| PostgreSQL | Planned database integration |

## Architecture

The application is organized into four logical layers:

```text
StockPilot/
├── src/
│   └── stockpilot/
│       ├── domain/
│       │   ├── entities/
│       │   ├── value_objects/
│       │   ├── interfaces/
│       │   └── exceptions/
│       ├── application/
│       │   ├── services/
│       │   └── use_cases/
│       ├── infrastructure/
│       │   ├── repositories/
│       │   └── persistence/
│       └── presentation/
│           └── cli/
├── tests/
│   ├── unit/
│   └── integration/
├── docs/
├── pyproject.toml
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.11 or later
- Git

### Installation

Clone the repository and move into its directory:

```powershell
git clone https://github.com/shivamnayakk/StockPilot.git
cd StockPilot
```

Create and activate a virtual environment in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

For macOS/Linux, activate it with:

```bash
source .venv/bin/activate
```

Install StockPilot with its development dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### Testing

When tests have been added, run them with:

```powershell
python -m pytest
```

Add tests as features are implemented. The application and its tests are
currently scaffolding.
