# Mandelbrot Set Visualiser

A small Python program that draws the Mandelbrot set.

## How it works

1. **Grid:** every pixel is mapped to a complex number `c`.
2. **Recurrence:** start with `z = 0` and repeat `z = z*z + c`.
3. **Escape condition:** if `|z| > 2`, the point will run off to infinity.
4. **Maximum iterations:** if it has not escaped after `MAX_ITER` steps, we treat it as inside the set.
5. **Colouring:** each pixel is coloured by the step at which it escaped.

## How to run

```
pip install -r requirements.txt
python mandelbrot.py
```

Or open `mandelbrot.ipynb` with `jupyter notebook`.

## Things you can change

| Setting | Meaning |
|---|---|
| `WIDTH`, `HEIGHT` | resolution |
| `MAX_ITER` | iteration limit |
| `X_MIN`, `X_MAX`, `Y_MIN`, `Y_MAX` | region of the complex plane |
| `COLOUR_MAP` | any matplotlib colour map |

To zoom in, try `X_MIN, X_MAX = -0.8, -0.7`, `Y_MIN, Y_MAX = 0.05, 0.125` and `MAX_ITER = 300`.
