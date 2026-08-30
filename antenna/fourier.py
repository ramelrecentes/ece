#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Apr 27 21:59:02 2026

@author: ramel
"""

import numpy as np
import matplotlib.pyplot as plt

# Time axis
t = np.linspace(0, 2 * np.pi, 1000)

# Fundamental frequency (1st Harmonic)
h1 = (4 / np.pi) * np.sin(1 * t)

# 3rd Harmonic
h3 = (4 / np.pi) * (1 / 3) * np.sin(3 * t)

# 5th Harmonic
h5 = (4 / np.pi) * (1 / 5) * np.sin(5 * t)

# 7th Harmonic
h7 = (4 / np.pi) * (1 / 7) * np.sin(7 * t)

# --- UNCOMMENT BELOW TO ADD HARMONICS ---
square_wave = h1
# square_wave += h3
# square_wave += h5
# square_wave += h7

# Plotting logic
plt.figure(figsize=(10, 6))
plt.plot(t, square_wave, label='Resulting Wave', color='blue', lw=2)

# Optional: Draw the ideal square wave for comparison
plt.step(t, np.sign(np.sin(t)), where='post', color='red', alpha=0.3, linestyle='--', label='Ideal Square')

plt.title("Fourier Series Approximation of a Square Wave")
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.axhline(0, color='black', lw=1)
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()