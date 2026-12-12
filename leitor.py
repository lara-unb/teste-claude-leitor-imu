import csv
import sys
import time

import serial


def abrir(porta, velocidade):
    return serial.Serial(porta, velocidade, timeout=1)


def ler_angulo(conexao):
    linha = conexao.readline().decode(errors="ignore").strip()
    if not linha:
        return None
    try:
        return float(linha)
    except ValueError:
        return None


def gravar(arquivo, instante, angulo):
    with open(arquivo, "a", newline="") as saida:
        csv.writer(saida).writerow([instante, angulo])


def main():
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
