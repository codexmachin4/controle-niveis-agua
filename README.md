# 💧 Controle de Níveis de Água

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Status](https://img.shields.io/badge/Status-Concluído-success?style=for-the-badge)
![Biblioteca](https://img.shields.io/badge/Biblioteca-Colorama-yellow?style=for-the-badge)
![Paradigma](https://img.shields.io/badge/Programação-Estruturada-purple?style=for-the-badge)
![Terminal](https://img.shields.io/badge/Interface-Terminal-black?style=for-the-badge)
![GitHub](https://img.shields.io/badge/Repositório-GitHub-181717?style=for-the-badge&logo=github)

## 📌 Descrição

Este projeto simula um sistema de monitoramento de um reservatório de água executado no terminal.

O programa utiliza a biblioteca `colorama` para exibir mensagens coloridas conforme o nível do reservatório, além de apresentar uma tabela com status, barra visual em ASCII, validações de consistência e menu interativo.

A proposta aplica conceitos de:

- listas;
- funções;
- dicionários;
- estruturas condicionais;
- laços de repetição;
- bibliotecas externas;
- validação de dados;
- programação estruturada;
- simulação de um sistema real de monitoramento.

---

## 🎯 Objetivo

Criar um sistema simples, didático e funcional para representar os níveis de água de um reservatório.

O programa deve:

- armazenar os níveis em uma lista;
- associar cada nível a uma cor;
- validar se a lista está correta;
- verificar se as mensagens correspondem aos níveis esperados;
- exibir uma tabela organizada no terminal;
- mostrar barras visuais de percentual;
- permitir interação por meio de menu.

---

## 🌊 Níveis do reservatório

| Nível | Situação | Percentual simulado | Cor |
|------|----------|---------------------|-----|
| 1 | Muito baixo (crítico) | 10% | Vermelho |
| 2 | Baixo | 30% | Amarelo |
| 3 | Médio | 60% | Verde |
| 4 | Alto | 85% | Ciano |
| 5 | Muito alto (alerta) | 98% | Azul |

---

## 🧠 Conceitos utilizados

### Lista

A lista `niveis_reservatorio` armazena as situações possíveis do reservatório:

```python
niveis_reservatorio = [
    "Muito baixo (critico)",
    "Baixo",
    "Medio",
    "Alto",
    "Muito alto (alerta)"
]
```

A lista é percorrida com `enumerate()`, permitindo exibir automaticamente o número do nível e sua respectiva mensagem.

---

### Dicionário

O dicionário `MAPEAMENTO_CORES` associa cada nível a uma cor da biblioteca Colorama:

```python
MAPEAMENTO_CORES = {
    1: Fore.RED,
    2: Fore.YELLOW,
    3: Fore.GREEN,
    4: Fore.CYAN,
    5: Fore.BLUE
}
```

Isso torna o código mais organizado e facilita futuras alterações.

---

### Funções

O projeto foi dividido em funções para melhorar a organização, reutilização e leitura do código.

| Função | Finalidade |
|-------|------------|
| `validar_lista()` | Verifica se a lista existe, possui 5 níveis e contém textos válidos |
| `definir_cor(nivel)` | Retorna a cor correspondente ao nível informado |
| `verificar_correspondencia()` | Confere se cada mensagem corresponde à posição esperada |
| `desenhar_barra()` | Cria linhas visuais com caracteres ASCII |
| `desenhar_nivel_barras()` | Exibe uma barra gráfica representando o percentual do nível |
| `exibir_situacao_reservatorio()` | Mostra a tabela principal do monitoramento |
| `extrair_nivel_da_mensagem()` | Identifica o nível a partir do texto da mensagem |
| `testar_consistencia()` | Executa uma checagem geral da lista |
| `menu_principal()` | Exibe o menu de interação do sistema |

---

### Biblioteca Colorama

A biblioteca `colorama` permite exibir textos coloridos no terminal.

```python
from colorama import Fore, Style, init
init(autoreset=True)
```

O parâmetro `autoreset=True` ajuda a restaurar o estilo padrão do terminal após cada impressão colorida.

---

## 🖥️ Funcionalidades do sistema

O sistema apresenta um menu com três opções:

```text
==================================================
               MENU PRINCIPAL
==================================================
1 - Monitorar reservatorio
2 - Executar teste de consistencia
3 - Sair
==================================================
```

### 1. Monitorar reservatório

Exibe a tabela completa dos níveis, cores, status e percentual visual.

### 2. Executar teste de consistência

Verifica se a lista está válida e se as mensagens correspondem aos níveis esperados.

### 3. Sair

Encerra o programa de forma organizada.

---

## 💻 Exemplo de saída

```text
======================================================================
               SISTEMA DE MONITORAMENTO DO RESERVATORIO
================================================================------
NIVEL  | SITUACAO                            | STATUS   | NIVEL (%)
----------------------------------------------------------------------
Nivel 1   | Muito baixo (critico)            | [OK]     | [#.........] 10%
Nivel 2   | Baixo                            | [OK]     | [###.......] 30%
Nivel 3   | Medio                            | [OK]     | [######....] 60%
Nivel 4   | Alto                             | [OK]     | [########..] 85%
Nivel 5   | Muito alto (alerta)              | [OK]     | [#########.] 98%
----------------------------------------------------------------------
Monitoramento finalizado.
```

No terminal real, cada nível será exibido com sua cor correspondente.

---

## ▶️ Como executar o projeto

1. Clone o repositório:

```bash
git clone https://github.com/codexmachin4/controle-niveis-agua.git
```

2. Acesse a pasta do projeto:

```bash
cd controle-niveis-agua
```

3. Instale a biblioteca necessária:

```bash
pip install colorama
```

4. Execute o programa:

```bash
python app.py
```

---

## 📁 Estrutura do projeto

```text
controle-niveis-agua/
│
├── app.py
└── README.md
```

---

## 🧪 Validações implementadas

O sistema não apenas exibe os níveis, mas também verifica se os dados estão consistentes.

As validações incluem:

- lista vazia;
- lista com quantidade diferente de 5 níveis;
- elementos vazios ou inválidos;
- mensagens fora da posição esperada;
- nível fora do intervalo de 1 a 5;
- parâmetro de nível que não seja inteiro.

Essas verificações tornam o programa mais seguro, organizado e próximo de uma aplicação real.

---

## 🔎 Representação visual no terminal

O sistema utiliza barras ASCII para representar o nível do reservatório:

```text
[#.........] 10%
[###.......] 30%
[######....] 60%
[########..] 85%
[#########.] 98%
```

Legenda:

- `#` representa parte preenchida;
- `.` representa parte vazia;
- as cores destacam a gravidade ou situação de cada nível.

---

## 🚀 Possíveis melhorias futuras

- Permitir leitura de dados de sensores reais;
- Aceitar entrada manual do nível atual;
- Salvar registros em arquivo `.txt` ou `.csv`;
- Criar histórico de monitoramento;
- Gerar gráficos;
- Criar uma interface gráfica;
- Enviar alertas automáticos para operadores.

---

## ✅ Status

Projeto finalizado para fins acadêmicos, com código estruturado, menu interativo, validação de dados, uso da biblioteca Colorama e exibição visual no terminal.

---

## 📄 Licença

Este projeto pode ser utilizado livremente para fins educacionais.
