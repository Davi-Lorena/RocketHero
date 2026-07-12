# 🚀 RocketHero

### Exercício de Programação Orientada a Objetos com Python — Rocketseat

[![Python](https://img.shields.io/badge/Language-Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Rocketseat](https://img.shields.io/badge/Trilha-Rocketseat-8257E5?logo=rocket&logoColor=white)](https://www.rocketseat.com.br/)
[![POO](https://img.shields.io/badge/Paradigma-Orientado%20a%20Objetos-green)]()

</div>

---

## 📖 Sobre

Projeto desenvolvido durante a trilha de **Python da Rocketseat**, com foco na prática dos pilares da **Programação Orientada a Objetos**. O sistema modela personagens de um jogo — heróis e inimigos — aplicando encapsulamento, herança e polimorfismo em um único arquivo Python bem estruturado.

---

## 🧠 Conceitos Aplicados

| Conceito | Como aparece no projeto |
|---|---|
| **Encapsulamento** | Atributos privados com `__` (ex: `__nome`, `__vida`, `__nivel`) acessados via getters |
| **Herança** | `Heroi` e `Inimigo` herdam de `Personagem` via `super().__init__()` |
| **Polimorfismo** | Método `exibir_detalhes()` sobrescrito em cada subclasse com comportamento próprio |
| **Abstração** | Importação de `ABC` e `abstractmethod` para base das classes |

---

## 🗂️ Estrutura do Projeto

```text
.
└── rocket_hero.py      # Definição das classes Personagem, Heroi e Inimigo
```

---

## 🏗️ Diagrama de Classes

```
         Personagem
        ┌─────────────────────────┐
        │ - __nome                │
        │ - __vida                │
        │ - __nivel               │
        ├─────────────────────────┤
        │ + get_nome()            │
        │ + get_vida()            │
        │ + get_nivel()           │
        │ + exibir_detalhes()     │
        └────────────┬────────────┘
                     │
          ┌──────────┴──────────┐
          │                     │
       Heroi                 Inimigo
  ┌──────────────┐       ┌──────────────┐
  │ - __hab...   │       │ - __tipo     │
  ├──────────────┤       ├──────────────┤
  │ + get_hab...()│      │ + get_tipo() │
  │ + exibir_... │       │ + exibir_... │
  └──────────────┘       └──────────────┘
```

---

## ⚙️ Como Executar

```bash
# Clone o repositório
git clone https://github.com/Davi-Lorena/RocketHero.git
cd RocketHero

# Execute o script
python3 rocket_hero.py
```

---

## 👤 Autor

**Davi da Silva Lorena**
