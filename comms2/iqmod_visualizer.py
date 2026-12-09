# -*- coding: utf-8 -*-
"""
IQ Modulator Simulation

An IQ (In-phase and Quadrature) modulator encodes data onto a carrier wave by 
independently controlling its amplitude and phase. It achieves this by combining 
two orthogonal carrier signals shifted 90° apart (cosine and sine). By varying 
the amplitudes of the I and Q baseband inputs, this architecture can synthesize 
complex modulation schemes such as ASK, FSK, PSK, and QAM.

https://www.allaboutcircuits.com/textbook/radio-frequency-analysis-design/radio-frequency-demodulation/understanding-i-q-signals-and-quadrature-modulation/

This script simulates the time-domain output of an IQ modulator and plots it 
against an unmodulated in-phase reference carrier to visualize the resulting 
phase shift and amplitude scaling.

#Ramel Recentes ramel.recentes@lsu.edu.ph 

"""

import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. User Parameters
# ==========================================
# Baseband I (In-phase) and Q (Quadrature) amplitude weights.
# These values determine the resultant vector's magnitude sqrt(I^2 + Q^2) 
# and phase shift arctan(Q / I).
# Example test pairs: 
#   I = 0, Q = 1        -> 90° phase shift, unity amplitude
#   I = 0.866, Q = 0.5  -> ~30° phase shift, unity amplitude
I = 0.866
Q = 0.5

# Carrier wave frequency in Hertz (Hz)
fc = 1e6

# ==========================================
# 2. Signal & Time-Axis Setup
# ==========================================
# Derived angular frequency (rad/s) and carrier period (seconds)
w = 2 * np.pi * fc
T = 1 / fc

# Generate a time array spanning 2 full carrier cycles with 1,000 samples per cycle
samples_per_cycle = 1000
t = np.arange(0, 2 * T, step=T / samples_per_cycle)

# ==========================================
# 3. Signal Generation
# ==========================================
# Modulate the orthogonal carrier components with the I and Q weights
S_in_phase = I * np.cos(w * t)     # In-phase component (0° reference)
S_quadrature = Q * np.sin(w * t)   # Quadrature component (90° shifted)

# Unmodulated in-phase (I) reference carrier for visual phase/amplitude comparison
R = np.cos(w * t)

# Add the signals to produce the final modulated RF/passband signal
# Note: Some references subract the signals  (I*cos - Q*sin)
S = S_in_phase + S_quadrature

# ==========================================
# 4. Visualization
# ==========================================
# Plot the unmodulated reference wave
plt.plot(t, R, color="blue", linestyle='--', label='Reference (In-Phase)')

# Plot the resulting modulated output wave
plt.plot(t, S, color='green', label='Modulator Output')

# Configure chart labels, grid, and legend
plt.title(f"IQ Modulator Visualization (I={I}, Q={Q})")
plt.ylabel('Amplitude')
plt.xlabel('Time (s)')
plt.grid(visible=True)
plt.legend(loc='upper right')

plt.show()