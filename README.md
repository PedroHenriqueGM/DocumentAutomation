# Document Automation Pipeline

Solução de automação desenvolvida em Python para
processamento de documentos PDF, extração de dados,
validação de informações e geração de relatórios Excel.

## Objetivo

Reduzir atividades operacionais repetitivas, minimizar
erros manuais e garantir a rastreabilidade do
processamento de documentos em lote.

## Funcionalidades

- Extração de texto de arquivos PDF.
- Classificação de faturas, recibos e comprovantes.
- Extração de campos utilizando expressões regulares.
- Validação de campos obrigatórios, datas e valores.
- Tratamento de exceções por documento.
- Detecção de arquivos duplicados com SHA-256.
- Geração de relatórios Excel com três abas:
  Processados, Erros e Duplicados.
- Registro de logs de execução.

## Tecnologias

- Python 3.13
- PDFPlumber
- Pandas
- Openpyxl
- Regex
- Hashlib
- Logging
- Git

## Fluxo de processamento

```mermaid
flowchart TD
    A[Documentos PDF] --> B[Verificação SHA-256]
    B --> C{Duplicado?}
    C -->|Sim| D[Registrar duplicidade]
    C -->|Não| E[Extrair texto e classificar]
    E --> F[Extrair e validar campos]
    F --> G{Documento válido?}
    G -->|Sim| H[Registrar dados]
    G -->|Não| I[Registrar erro]
    D --> J[Relatório Excel]
    H --> J
    I --> J
```

## Instalação

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução

Crie uma pasta input na raiz do projeto e copie
os PDFs da pasta samples para ela.

Execute:

```bash
python main.py
```

O relatório será gerado na pasta reports e os
registros de execução na pasta logs.

## Demonstração

O projeto inclui documentos fictícios para demonstrar:

- Processamento de documentos válidos.
- Identificação de campos ausentes.
- Rejeição de datas inválidas.
- Tratamento de PDFs corrompidos.
- Detecção de arquivos duplicados.

## Limitações

- Suporte inicial a formatos documentais conhecidos.
- Não realiza OCR de documentos digitalizados.
- A deduplicação identifica arquivos binariamente
  idênticos dentro de cada execução.

## Possíveis evoluções

- Agendamento com Task Scheduler ou Cron.
- Implantação em ambiente cloud.
- OCR e suporte a novos formatos documentais.

