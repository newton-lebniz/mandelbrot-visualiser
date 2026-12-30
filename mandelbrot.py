import matplotlib.pyplot as plt

#settings
WIDTH = 800 #resolution
HEIGHT = 600
MAX_ITER = 100 #iteration limit

X_MIN, X_MAX = -2.0, 0.6 #real axis
Y_MIN, Y_MAX = -1.2, 1.2 #imaginary axis

COLOUR_MAP = "hot" #you can try: inferno,magma,viridis,twilight

def escape_time(c):
    """Return the step at which z escapes or 0 if it never does"""
    z=0
    for n in range(1,MAX_ITER + 1):
        z = z*z +c #recurrence
        if abs(z)>2: #escape condition
            return n
    return 0 

def make_grid():
    """Find the escape time for every point of the complex plane grid"""
    image = []
    for row in range(HEIGHT):
        imag = Y_MIN + (Y_MAX - Y_MIN)*row/(HEIGHT-1)
        line = []
        for col in range(WIDTH):
            real = X_MIN + (X_MAX - X_MIN) * col/(WIDTH-1)
            line.append(escape_time(complex(real,imag)))
        image.append(line)
    return image

def main():
    image = make_grid()

    plt.imshow(image, cmap=COLOUR_MAP, origin="lower",
               extent=[X_MIN, X_MAX, Y_MIN, Y_MAX])
    plt.colorbar(label="escape time (0 = did not escape)")
    plt.title("Mandelbrot Set")
    plt.xlabel("Real part")
    plt.ylabel("Imaginary part")
    plt.savefig("mandelbrot.png", dpi=200, bbox_inches="tight")
    plt.show()
    

main()