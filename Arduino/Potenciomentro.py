from pyfirmata import Arduino, util
import matplotlib.pyplot as plt
from serial.serialutil import SerialException
from time import sleep, time

board = None

plt.ion()
fig, ax = plt.subplots()
linha, = ax.plot([], [], '-o')
ax.set_xlabel('Tempo (s)')
ax.set_ylabel('Tensão (V)')
ax.set_title('Potenciômetro')
ax.grid(True)

tempos = []
valores = []
inicio = time()

def potenciometro(board):
    it = util.Iterator(board)
    it.start()

    board.analog[5].enable_reporting()

    while True:
        pot = board.analog[5].read()

        if pot is not None:
            tempos.append(time() - inicio)
            valores.append(pot*5)
            linha.set_data(tempos, valores)
            ax.relim()
            ax.autoscale_view()
            fig.canvas.draw()
            fig.canvas.flush_events()
        sleep(0.001)

def main():
    board = None
    try:
        board = Arduino('COM3')
        print("Conectado ao arduino")
        potenciometro(board)

    except SerialException as e:
        print("Erro ao abrir COM3:", e)
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print("Erro inesperado:", e)
    finally:
        if board is not None:
            board.exit()
        print("Conexão encerrada")

if __name__ == "__main__":
    main()