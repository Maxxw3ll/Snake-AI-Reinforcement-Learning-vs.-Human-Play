import matplotlib.pyplot as plt
from IPython import display

plt.ion()

def plot(puntuació, puntuació_mitjana):
    display.clear_output(wait=True)
    display.display(plt.gcf())
    plt.clf()
    plt.title('Entrenament')
    plt.xlabel('Generacions')
    plt.ylabel('Puntuació')
    plt.grid(True, linestyle= '-.', linewidth = 0.5, color = 'gray')
    plt.plot(puntuació)
    plt.plot(puntuació_mitjana)
    plt.legend(['Puntuació', 'Mitjana de Puntuacions'], loc= "upper right")
    plt.ylim(ymin=0)
    plt.text(len(puntuació)-1, puntuació[-1], str(puntuació[-1]))
    plt.text(len(puntuació_mitjana)-1, puntuació_mitjana[-1], str(puntuació_mitjana[-1]))
    plt.show(block=False)
    plt.pause(.1)