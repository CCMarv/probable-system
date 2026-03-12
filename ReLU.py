def ReLU(x):
    return max(0, x)

def draw_ReLU():
    import matplotlib.pyplot as plt
    import numpy as np

    x = np.linspace(-10, 10, 100)
    y = [ReLU(i) for i in x]

    plt.plot(x, y)
    plt.title('ReLU Activation Function')
    plt.xlabel('Input')
    plt.ylabel('Output')
    plt.grid()
    plt.show()