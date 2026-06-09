from pyfirmata import Arduino, util
from serial.serialutil import SerialException
from time import sleep

board = None
freq = 500 #         em Hz
debounce = 0.05 #    em segundos

#Configurando porta serial
port = 'COM3'

def button_debounce(button, debounce):
    first = button.read() #         Primeira medicao
    sleep(debounce) #               Debounce
    seconde = button.read() #       segunda medicao

    #Verifica se o estado pemanece o mesmo depois do debounce
    if first == seconde:
        return first
    else:
        return None

#Verifica se o butao foi precionado
def button_start(button, led, freq, debounce):
    while True:
        estado = button_debounce(button, debounce)
        if estado is None:
            continue
        if estado is True:
            led.write(0)
        else:
            led.write(1)
        sleep(1/freq)

def main():
    try:
        #Conectando a porta serial
        board = Arduino(port)

        #Iniciando leitura dos pinos
        it = util.Iterator(board)
        it.start()

        #Configurando GPIO
        button = board.get_pin('d:3:i') #     Pino digital 4 como entrada
        led = board.get_pin('d:12:o') #       Pino digital 13 como saida
        led.write(0) # Define estado inicial do led

        sleep(1)

        button_start(button, led, freq, debounce)

    except SerialException as erro:
        print("Erro ao conectar a porta serial:", erro)

    except KeyboardInterrupt:
        print("Processo interrompido pelo usuario:")

    except Exception as erro:
        print("Erro inesperado:", erro)

    finally:
        if board is not None:
            led.write(0)
            board.exit()
        print("Conexao encerrado:")

if __name__ == "__main__":
    main()