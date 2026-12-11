# Controle Financeiro (Python 3.14 + Flask + SQLite)

Site de controle financeiro pessoal que roda **no seu computador**. Seus dados ficam
em um único arquivo (`dados/financeiro.db`) e não vão para a internet.

## Estrutura

```
controle-financeiro/
├── app.py                    ← o arquivo que você executa
├── requirements.txt          ← lista de pacotes (só o Flask)
├── LEIA-ME.md                ← este guia
├── financeiro/
│   ├── __init__.py           ← monta o site (segurança, filtros de formatação)
│   ├── banco.py              ← SQLite: cria as tabelas sozinho na 1ª execução
│   ├── dinheiro.py           ← cálculos e formatação com Decimal (R$, DD/MM/AAAA)
│   ├── validacao.py          ← confere tudo o que é digitado
│   ├── servicos.py           ← regras: parcelas, recorrência, totais, filtros
│   ├── rotas.py              ← as páginas do site
│   ├── templates/            ← HTML das páginas
│   └── static/
│       ├── css/estilo.css
│       └── js/app.js
├── testes/test_app.py        ← testes automáticos
├── dados/                    ← criada sozinha: seu banco de dados
└── backups/                  ← criada sozinha: cópias de segurança
```

## Passo a passo para quem nunca programou

### 1) Instale o Python 3.14

1. Abra https://www.python.org/downloads/
2. Procure a lista de versões e escolha uma **3.14.x** (a mais nova da série 3.14).
   O botão grande do topo pode oferecer outra versão: ignore e escolha a 3.14.
3. **Windows:** abra o instalador e marque **“Add python.exe to PATH”** antes de clicar em *Install Now*.
   **Mac:** abra o instalador `.pkg` e siga as telas.
   **Linux:** use o gerenciador da sua distribuição ou o pyenv.

### 2) Baixe e abra a pasta do projeto

1. Descompacte o arquivo `controle-financeiro.zip` (botão direito → *Extrair tudo*).
2. Coloque a pasta `controle-financeiro` num lugar fácil, como a Área de Trabalho.

### 3) Abra o terminal dentro da pasta

- **Windows:** abra a pasta no Explorador, clique na barra de endereço, apague o texto,
  digite `cmd` e aperte Enter. Abre uma janela preta já dentro da pasta.
- **Mac:** clique com o botão direito na pasta → *Novo Terminal na Pasta*
  (se não aparecer: Ajustes do Sistema → Teclado → Atalhos → Serviços → ative).
- **Linux:** clique com o botão direito na pasta → *Abrir no Terminal*.

### 4) Digite os comandos (um por vez, apertando Enter)

**Windows**

```
py -3.14 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python app.py
```

**Mac / Linux**

```
python3.14 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

- O 1º comando cria um “ambiente” só para este programa (leva alguns segundos).
- O 2º instala o Flask (precisa de internet, só na primeira vez).
- O 3º liga o site. O navegador abre sozinho em **http://127.0.0.1:8000**.

### 5) Para usar de novo outro dia

Abra o terminal na pasta (passo 3) e rode **somente o último comando** (o que termina em `app.py`).

### 6) Para desligar

Volte à janela do terminal e aperte **Ctrl + C**.

## Primeiros passos no site

1. Vá em **Salário base** e informe o valor e o mês em que ele começa a valer.
2. Clique em **Nova saída** e **Nova entrada** para lançar movimentações.
3. Em **Repetição** você escolhe: lançamento único, **parcelado** (divide o total) ou
   **fixo todo mês**. Os meses seguintes entram como *pendentes*.
4. Na **Visão geral**, troque o mês e o ano para ver cada período.
5. Em **Movimentações**, use busca e filtros e clique em **Exportar CSV** (abre no Excel).

## Como o saldo é calculado

- **Total de entradas** = salário base + outras entradas do mês.
- **Saldo atual** = (salário + entradas já recebidas) − saídas já pagas.
- **Saldo previsto** = total de entradas − total de saídas, incluindo pendentes.

## Backup e restauração

- Botão **Baixar backup dos dados** (menu à esquerda): salva uma cópia em `backups/` e baixa.
- Para restaurar: feche o programa, troque `dados/financeiro.db` pela cópia
  (renomeie a cópia para `financeiro.db`) e abra de novo.
- Dica: copie também a pasta `dados/` de tempos em tempos para um pen drive ou nuvem.

## Problemas comuns

| Mensagem | O que fazer |
|---|---|
| `py` ou `python3.14` não é reconhecido | Reinstale o Python marcando “Add python.exe to PATH” e abra um terminal novo. |
| `No matching distribution` / erro ao instalar | Confira a internet e rode o comando 2 de novo. |
| `Address already in use` | Outra coisa usa a porta 8000. Windows: `set PORTA=8010` antes do comando 3. Mac/Linux: `PORTA=8010 .venv/bin/python app.py`. |
| Página não abre | Digite `http://127.0.0.1:8000` na barra do navegador, com o terminal ainda aberto. |
| Aviso “development server” | Normal: o programa é para uso pessoal, só neste computador. |

## Testes (opcional)

```
.venv\Scripts\python -m unittest discover -s testes -v      (Windows)
.venv/bin/python -m unittest discover -s testes -v          (Mac/Linux)
```

## Segurança

- O site só aceita conexões **deste computador** (`127.0.0.1`).
- Todo SQL usa parâmetros (`?`), sem montar texto com dados digitados.
- Formulários têm token anti-CSRF; páginas têm política de segurança (CSP) e escapam HTML.
- Valores ficam em **centavos inteiros** no banco e usam `Decimal` nos cálculos.
- O CSV neutraliza células que começam com `=`, `+`, `-` ou `@`.
