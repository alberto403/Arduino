from pyfirmata import Arduino, util
from serial.serialutil import SerialException
from time import sleep

board = None

#Funacao faz o led ligado a porta 13 piscar com periodo de 1 segundo
def piscarLed(board):
    while True:
            board.digital[12].write(1)
            sleep(0.5)
            board.digital[12].write(0)
            sleep(0.5)

def main():
    try:
        board = Arduino('COM3')
        print("Conectado ao arduino")
        piscarLed(board)
    except SerialException as e:
        print("Erro ao abrir COM3:", e)
    except KeyboardInterrupt:
        print("Interrompido pelo usuário")
    except Exception as e:
        print("Erro inesperado:", e)
    finally:
        if board is not None:
            board.digital[13].write(0)
            board.exit()
        print("Conexão encerrada")

if __name__ == "__main__":
    main()