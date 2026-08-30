#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Apr 27 21:59:02 2026

@author: ramel
"""
import numpy as np
import matplotlib.pyplot as plt

# Time axis: 0 to 2*pi
t = np.linspace(0, 2 * np.pi, 1000)

# Calculating individual harmonics (4/pi * 1/n * sin(n*t))
h1  = (4 / np.pi) * (1 / 1)  * np.sin(1 * t)
h3  = (4 / np.pi) * (1 / 3)  * np.sin(3 * t)
h5  = (4 / np.pi) * (1 / 5)  * np.sin(5 * t)
h7  = (4 / np.pi) * (1 / 7)  * np.sin(7 * t)
h9  = (4 / np.pi) * (1 / 9)  * np.sin(9 * t)
h11 = (4 / np.pi) * (1 / 11) * np.sin(11 * t)
h13 = (4 / np.pi) * (1 / 13) * np.sin(13 * t)
h15 = (4 / np.pi) * (1 / 15) * np.sin(15 * t)

# --- UNCOMMENT ONE BY ONE TO SEE THE EVOLUTION ---
square_wave = h1+h3
# square_wave += h3
# square_wave += h5
# square_wave += h7
# square_wave += h9
# square_wave += h11
# square_wave += h13
# square_wave += h15

# Plotting
plt.figure(figsize=(12, 6))
plt.plot(t, square_wave, label='Fourier Approximation', color='teal', lw=2)

# Ideal Square Wave for reference
plt.step(t, np.sign(np.sin(t)), where='post', color='orange', alpha=0.4, linestyle='--', label='Ideal Square')

plt.title(f"Approximating a Square Wave up to the 15th Harmonic")
plt.xlabel("Time (radians)")
plt.ylabel("Amplitude")
plt.axhline(0, color='black', lw=1)
plt.legend(loc='upper right')
plt.grid(True, linestyle=':', alpha=0.6)
plt.show()