from pyfirmata import Arduino, util
from serial.serialutil import SerialException
from time import sleep

board = None
freq = 500 #       em Hz
debounce = 0.02 #  em segundos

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
def button_start(button, led, freq, debounce, estado_led, use_pullup):
    last_pressed = False # Estado anterior

    try:
        while True:
            estado = button_debounce(button, debounce)
            if estado is None:
                continue

            # Normalize para boolean 'pressed'
            if use_pullup:
                if not estado:
                    pressed = True
                else:
                    pressed = False
            else:
                if estado:
                    pressed = True
                else:
                    pressed = False

            # Detecta borda de pull up
            if pressed and not last_pressed:
                # inverte estado do led
                if estado_led:
                    led.write(0)
                else:
                    led.write(1)

                estado_led = not estado_led
            
            # Atualiza estado anterior
            last_pressed = pressed

            sleep(1/freq)

    except KeyboardInterrupt:
        return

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

        # Define estado inicial do led
        led.write(0)

        sleep(1)

        button_start(button, led, freq, debounce, estado_led = False, use_pullup= True)
       
    except SerialException as erro:
        print("Erro ao conectar a porta serial:", erro)

    except Exception as erro:
        print("Erro inesperado:", erro)

    finally:
        if board is not None:
            led.write(0)
            board.exit()
        print("Conexao encerrado:")

if __name__ == "__main__":
    main()