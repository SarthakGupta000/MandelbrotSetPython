# MandelBrot Set Python

A terminal-based Mandelbrot set visualizer written in Python.

## How it works

The program maps each pixel in a grid to a point in the complex plane and applies the standard Mandelbrot recurrence `z = z² + c`. Points whose magnitude stays ≤ 2 after a given number of iterations are considered part of the set (rendered as `#`); the rest diverge (rendered as `.`).

## Usage

```bash
python main.py
```

This runs with default settings: 100 iterations on a 20×20 grid.

To customize, edit the call in `main.py`:

```python
main(precision=100, side=20)
```

- `precision` — max iterations per point (higher = finer detail)
- `side` — grid size (produces a `side × side` ASCII output)

## Files

- `main.py` — entry point, sets up grid and prints result
- `util.py` — core math (complex coordinate mapping, iteration, Mandelbrot membership test, grid filling)
