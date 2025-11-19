# Future Skills Lab – Sistema de Recomendação de Carreiras

Este projeto foi desenvolvido como parte da disciplina **Pensamento Computacional e Automação com Python**, no 1º ano de Ciência da Computação – FIAP.

O objetivo é criar um sistema simples, orientado a objetos, capaz de:

- Analisar competências do usuário,
- Comparar com requisitos de carreiras do futuro,
- Gerar recomendações personalizadas.

O projeto utiliza Python, classes, listas e dicionários, com uma interface via terminal (CLI).

---

## 🎯 Objetivo do Sistema

O sistema funciona como um **orientador de carreira básico**, que avalia o nível de competências do usuário e indica carreiras que mais combinam com ele.

As carreiras estão definidas previamente em um arquivo de dados, cada uma com três competências principais e níveis recomendados.

---

## 🧠 Estrutura Lógica

O projeto foi organizado seguindo os conceitos de **programação orientada a objetos (POO)**.

### **Principais classes**
- **Perfil** → representa o usuário e suas competências  
- **Competencia** → representa uma habilidade individual e seu nível de domínio  
- **Carreira** → representa uma profissão e suas competências exigidas  
- **Recomendador** → faz o cálculo de afinidade entre o perfil e as carreiras disponíveis  

As carreiras são armazenadas usando **dicionários** dentro de um arquivo Python (`carreiras_padrao.py`).

---

## 📁 Estrutura de Pastas do Projeto


MINI SOFTWARE DE RECOMENDAÇÃO/
│
├── main.py
│
├── models/
│ ├── perfil.py
│ ├── competencia.py
│ └── carreira.py
│
├── services/
│ ├── recomendador.py
│ └── competencia_loader.py
│
├── data/
│ ├── carreiras_padrao.py
│
└── README.md


## ▶️ Como Executar o Programa

Certifique-se de que está dentro da pasta do projeto e rode:

```bash
python main.py
