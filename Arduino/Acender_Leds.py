from pyfirmata import Arduino, util
from serial.serialutil import SerialException
from time import sleep

board = None

# Acende leds se estado for 1 e apaga se estado for 0
def estado_leds(board, leds, estado):
    for led in leds:
        board.digital[led].write(estado)

def main():
    
    try:
        leds = [12, 11, 10, 9, 8]
        board = Arduino('COM3')
        print("Conectado ao arduino")
        estado_leds(board, leds, 1)
        input("Precione enter para desligar os leds:")
    except SerialException as e:
        print("Erro ao abrir COM3:", e)
    except KeyboardInterrupt:
        print("Interrompido pelo usuário")
    except Exception as e:
        print("Erro inesperado:", e)
    finally:
        if board is not None:
            estado_leds(board, leds, 0)
            board.exit()
        print("Conexão encerrada")

if __name__ == "__main__":
    main()