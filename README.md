# Leitor de Ângulos da IMU

Programa para leitura, visualização e registro de ângulos enviados por uma IMU através da porta serial. Utilizado na bancada de testes de reabilitação do LARA.

## Como instalar

1. Clone ou baixe este repositório.
2. Certifique-se de que o Python esteja instalado.
3. Instale as dependências executando:

```bash
pip install -r requirements.txt
```

### Dependências

- `pyserial>=3.5`

## Como rodar

1. Conecte a IMU à porta USB do notebook.
2. Identifique a porta serial utilizada pelo dispositivo.
3. Execute o programa:

```bash
python leitor.py
```

Por padrão, o programa utiliza a porta `/dev/ttyUSB0`, com velocidade de comunicação de **115200 baud**.

Para especificar outra porta serial, informe-a como argumento:

```bash
python leitor.py PORTA_SERIAL
```

Exemplo:

```bash
python leitor.py /dev/ttyUSB1
```

### Funcionamento

- O programa estabelece uma conexão serial com a IMU.
- Lê os dados recebidos pela porta serial, uma linha por vez.
- Converte os valores recebidos para números de ponto flutuante.
- Ignora linhas vazias ou valores que não podem ser convertidos.
- Exibe na tela o tempo decorrido desde o início da execução e o ângulo recebido.
- Registra os dados válidos no arquivo `angulos.csv`.

O tempo é calculado em segundos, com três casas decimais, a partir do início da execução do programa.

O arquivo `angulos.csv` é criado ou atualizado no diretório de execução, com os dados adicionados ao final do arquivo.

## Estrutura

```text
.
├── leitor.py
├── requirements.txt
└── angulos.csv       # Gerado durante a execução
```

- **leitor.py:** código principal responsável pela comunicação serial, leitura, exibição e gravação dos ângulos.
- **requirements.txt:** lista de dependências do projeto.
- **angulos.csv:** arquivo utilizado para armazenar os dados coletados.

### Formato dos dados

O arquivo `angulos.csv` contém duas colunas, sem cabeçalho:

| Coluna | Descrição |
|---|---|
| 1 | Tempo decorrido desde o início da execução (segundos) |
| 2 | Ângulo recebido da IMU |

Cada linha corresponde a uma leitura válida.

Exemplo ilustrativo:

```csv
0.125,12.5
0.248,13.2
0.371,14.0
```

## Hardware

O sistema é utilizado em uma bancada de testes de reabilitação do **LARA**.

Hardware informado:

- **IMU:** unidade de medição inercial responsável pelo envio dos valores de ângulo.
- **Conexão:** USB.
- **Computador:** notebook utilizado para executar o programa.

### Configuração de comunicação

| Parâmetro | Configuração |
|---|---|
| Interface | Serial via USB |
| Velocidade | 115200 baud |
| Timeout de leitura | 1 segundo |
| Porta serial padrão | `/dev/ttyUSB0` |
| Formato esperado | Um valor numérico por linha |

### Informações adicionais

- Modelo da IMU: YostLab 3-Space
- Sistema operacional utilizado: Ubuntu 22.04
- Formato e unidade dos ângulos enviados pela IMU: graus, um valor por linha
- Configuração de comunicação serial da IMU: 115200 baud, 8N1
