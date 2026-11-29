import numpy as np
import time

def show(setka, t):
    print(t)
    chars = np.where(setka==1, "#", ".")
    for row in chars:
        print(" ".join(row))

def step(setka: np.ndarray) -> np.ndarray:
    frame = np.pad(setka, pad_width=1, mode="constant", constant_values=0)
    neighbours = (frame[0:-2, 1:-1] +
                  frame[0:-2, 2:] +
                  frame[1:-1, 2:] +
                  frame[2:, 2:] +
                  frame[2:, 1:-1] +
                  frame[2:, 0:-2] +
                  frame[1:-1, 0:-2] +
                  frame[0:-2, 0:-2])

    alive = setka == 1
    survive = alive & ((neighbours==2) | (neighbours==3))
    born = (~alive) & (neighbours==3)
    return (survive | born).astype(np.uint8)

rng = np.random.default_rng()
setka = rng.integers(0, 2, size=(20, 20), dtype=np.uint8)
for t in range(30):
    show(setka, t)
    setka = step(setka)
    time.sleep(0.5)
