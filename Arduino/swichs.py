from pyfirmata import Arduino, util
from serial.serialutil import SerialException
from time import sleep

def estado_leds(board, leds, estado):
    for led in leds:
        board.digital[led].write(estado)

def button_debounce(button, debounce):
    first = button.read() #         Primeira medicao
    sleep(debounce) #               Debounce
    seconde = button.read() #       segunda medicao

    #Verifica se o estado pemanece o mesmo depois do debounce
    if first == seconde:
        return first
    else:
        return None

# Retorna uma string binaria e acende os leds ao acionar os swichs
def dip_read(inputs, outputs):
    binary = ""

    for i, (input_pin, output_pin) in enumerate(zip(inputs, outputs)):
        bit = input_pin.read()
        if bit:
            output_pin.write(0)
            binary += "0"
        else:
            output_pin.write(1)
            binary += "1"
    return binary

#Verifica se o butao foi precionado
def button_start(button, inputs, outputs, freq, debounce, use_pullup):
    last_pressed = False # Estado anterior
    
    try:
        while True:
            binary = dip_read(inputs, outputs)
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
                print(binary)    
            
            # Atualiza estado anterior
            last_pressed = pressed

            sleep(1/freq)

    except KeyboardInterrupt:
        return

def main():
    try:
        # Definindo variaveis
        board = None
        porta = 'COM3' #                Nome da porta serial
        board = Arduino(porta) #        Conectando placa
        leds = [11, 10, 9, 8] #         Pinos ligados aos leds
        swichs = [7, 6, 5, 4] #         Pinos ligados aos swichs
        enter = 3 #                     Pino ligado ao botao enter
        freq = 500 #                    Frequencia em Hz
        debounce = 0.05 #               tempo de debounce em segundos

        outputs = [None, None, None, None]
        inputs = [None, None, None, None]

        # Iniciando iteracao de dados
        it = util.Iterator(board)
        it.start()

        # Configurando GPIOs
        for i, (led, swich) in enumerate(zip(leds, swichs)):
            outputs[i] = board.get_pin(f'd:{led}:o') #  Configurando leds
            inputs[i] = board.get_pin(f'd:{swich}:i') #  Configurando swichs
        enter = board.get_pin('d:3:i') #                Configurando enter
        
        sleep(1)
        print("Conexao iniciada:")

        estado_leds(board, leds, 0) # Desliga todos os leds
        button_start(enter, inputs, outputs, freq, debounce, use_pullup= True)

    except SerialException as erro:
        print("Erro ao conectar a porta serial:", erro)

    except Exception as erro:
        print("Erro inesperado:", erro)

    finally:
        if board is not None:
            estado_leds(board, leds, 0) # Desliga todos os leds
            board.exit()
        print("Conexao incerrada:")

if __name__ == "__main__":
    main()
