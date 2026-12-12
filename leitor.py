"""Lê valores de ângulo via porta serial e os registra em um arquivo CSV.

O script estabelece comunicação serial com um dispositivo externo (por padrão
na porta `/dev/ttyUSB0` a 115200 bps, ou na porta informada via argumento de
linha de comando) e entra em loop contínuo para ler linhas de texto,
convertê-las em números de ponto flutuante e salvar cada leitura válida junto
com o tempo decorrido no arquivo `angulos.csv`.
"""

import csv
import sys
import time

import serial


def abrir(porta, velocidade):
    """Abre e retorna uma conexão serial configurada.

    Args:
        porta (str): Identificador da porta serial (ex.: '/dev/ttyUSB0' ou 'COM3').
        velocidade (int): Taxa de transmissão em baud rate (ex.: 115200).

    Returns:
        serial.Serial: Objeto da conexão serial aberta com timeout de 1 segundo.
    """
    return serial.Serial(porta, velocidade, timeout=1)


def ler_angulo(conexao):
    """Lê uma linha da conexão serial e a converte para float.

    Args:
        conexao (serial.Serial): Instância ativa da conexão serial.

    Returns:
        float | None: O valor numérico lido da serial, ou None caso a linha
            esteja vazia ou não possa ser convertida para float.
    """
    linha = conexao.readline().decode(errors="ignore").strip()
    if not linha:
        return None
    try:
        return float(linha)
    except ValueError:
        return None


def gravar(arquivo, instante, angulo):
    """Adiciona uma linha com o instante e o ângulo em um arquivo CSV.

    Args:
        arquivo (str): Caminho ou nome do arquivo CSV de destino.
        instante (float): Tempo decorrido em segundos desde o início da coleta.
        angulo (float): Valor do ângulo registrado.
    """
    with open(arquivo, "a", newline="") as saida:
        csv.writer(saida).writerow([instante, angulo])


def main():
    """Executa o loop principal de leitura serial e gravação em CSV."""
    porta = sys.argv[1] if len(sys.argv) > 1 else "/dev/ttyUSB0"
    conexao = abrir(porta, 115200)
    inicio = time.time()
    while True:
        angulo = ler_angulo(conexao)
        if angulo is not None:
            instante = round(time.time() - inicio, 3)
            print(instante, angulo)
            gravar("angulos.csv", instante, angulo)


if __name__ == "__main__":
    main()
