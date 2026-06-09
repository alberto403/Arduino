from pyfirmata import Arduino, util
from serial.serialutil import SerialException
from time import sleep

def main():
    try:
        board = None
        porta = 'COM3'
        board = Arduino(porta)
        freq = 500 
        debounce = 0.05

        #Mapeando GPIO
        flag_pin = 12 # Flag de overflow/erro 

        leds = [11, #   Z3
                10, #   Z2
                9, #    Z1
                8] #    Z0
        
        swichs = [7, #  I3
                  6, #  I2
                  5, #  I1
                  4] #  I0
        
        enter_pin = 3 # Botão de enter

        saidas = [None, None, None, None]
        entradas = [None, None, None, None]

        # Iniciando iteracao de dados
        it = util.Iterator(board)
        it.start()

        # Inicializando GPIO
        for i, (led, swich) in enumerate(zip(leds, swichs)):
            saidas[i] = board.get_pin(f'd:{led}:o') #  Configurando leds
            entradas[i] = board.get_pin(f'd:{swich}:i') #  Configurando swichs
        flag = board.get_pin(f'd:{flag_pin}:o') # Configurando flag
        enter = board.get_pin(f'd:{enter_pin}:i') # Configurando enter
        
        sleep(1)
        print("Conexao iniciada:")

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
        print("Conexão encerrada:")

if __name__ == "__main__":
    main()