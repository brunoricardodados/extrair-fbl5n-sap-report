# Automação de Extração SAP (FBL5N)

## O Problema

Rotina manual de exportação de dados (FBL5N) lenta, repetitiva e sujeita a falhas humanas.

---

## A Solução

Desenvolvimento de script em Python para automatizar a interação com a GUI do SAP, realizando a extração de relatórios de partidas em aberto e aging para posterior análise de dados, eliminando intervenção manual.

---

## Pré-requisitos Técnicos (SAP)

Para a execução correta da automação, o ambiente SAP deve atender aos seguintes requisitos:

### 1. SAP GUI Scripting

O script realiza o controle da interface, exigindo que o scripting esteja habilitado tanto no servidor quanto na máquina cliente:

- **Servidor:** Parâmetro `sapgui/user_scripting = TRUE` (verificar via transação RZ11)
- **Cliente:** Opção "Enable scripting" ativada nas preferências da SAP GUI

### 2. Acessos e Permissões (Roles)

O perfil de usuário utilizado na automação necessita de:

- **Transações:** Acesso de execução e visualização às transações `FBL5N` (Partidas Abertas de Clientes), `F-28` (Baixa) e `S_ALR_87012168` (Aging)
- **Tabelas:** Permissão de leitura nas tabelas financeiras principais, como `BSEG`, `BSID`, `BSAD`, `KNA1` e `FAGLFLEXA`

### 3. Infraestrutura

- Acesso de rede garantido ao servidor SAP (conexão local ou via VPN ativa)

---

## Instalação e Execução (PowerShell)

Siga os passos abaixo no terminal (PowerShell ou CMD) para configurar o ambiente e rodar a automação.

### 1. Clonar o repositório e acessar a pasta
```powershell
git clone https://github.com/seu-usuario/automacao-sap-fbl5n.git
cd automacao-sap-fbl5n
```

### 2. Criar e ativar o ambiente virtual **(Recomendado)**

Isso isola as bibliotecas do projeto para não conflitar com outras instalações.
```powershell
# Cria o ambiente virtual chamado "venv"
python -m venv venv

# Ativa o ambiente virtual (Windows)
.\venv\Scripts\Activate
```

### 3. Instalar as dependências

Instala a biblioteca necessária (`pywin32`) listada no arquivo de requisitos.
```powershell
pip install -r requirements.txt
```

### 4. Executar o Robô

**⚠️ IMPORTANTE:** Antes de rodar o comando, certifique-se de que:
- O **SAP Logon está aberto**
- O **usuário já está logado** na tela inicial do SAP
```powershell
python main.py
```

---

## 📁 Estrutura do Projeto
```
automacao-sap-fbl5n/
│
├── main.py              # Código principal que gerencia a conexão com a sessão SAP
│                        # e executa a extração da FBL5N
│
├── requirements.txt     # Lista de dependências (pacote pywin32)
│
└── README.md           # Este arquivo
```

---

## Notas de Configuração

- Os IDs dos campos no código seguem o **padrão standard do SAP**
- Dependendo da versão do SAP GUI ou tema utilizado, pode ser necessário **ajustar os IDs**
- Use a ferramenta **Script Recording and Playback** do próprio SAP para identificar os IDs corretos dos campos

---

## Solução de Problemas

### Erro ao conectar com o SAP

- Verifique se o **SAP GUI está aberto** e você está logado
- Confirme que **não há múltiplas sessões SAP abertas**

### Erro "Scripting não habilitado"

- Verifique o parâmetro `sapgui/user_scripting` via transação **RZ11**
- Ative "Enable scripting" nas opções da SAP GUI

### Erro ao encontrar campos

- Use o **SAP Script Recording** para capturar os IDs corretos dos campos
- Ajuste os IDs no arquivo `main.py` conforme necessário

### Biblioteca pywin32 não encontrada
```powershell
pip install --upgrade pywin32
```

---

## Suporte

Para dúvidas ou problemas, abra uma issue no repositório.

---

**Desenvolvido com Python | Automatizando processos SAP**