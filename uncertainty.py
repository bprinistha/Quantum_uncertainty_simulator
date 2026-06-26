import streamlit as st
import numpy as np
import matplotlib.pyplot as plt


st.set_page_config(page_title="Quantum Uncertainty Simulation", layout="centered")
st.title("The Quantum Wave Packet Simulator")
st.markdown("Move the slider below to squeeze the position width and observe the effect.")


squeeze = st.slider("Squeeze Position Width (Increases Spatial Precision)",min_value=0.1, max_value=8.0, value=1.0, step=0.1)


x = np.linspace(-10, 10, 1000)
position_envelope = np.exp(-squeeze * x**2)
position_wave = position_envelope * np.sin(2 * np.pi * x)


k = np.linspace(-5, 5, 1000)
momentum_variance = 1.0 / squeeze
momentum_distribution = np.exp(-momentum_variance * k**2)


fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6))


ax1.plot(x, position_wave, color='#ff7f0e', lw=2)
ax1.fill_between(x, -position_envelope, position_envelope, color='#ff7f0e', alpha=0.1, label=r'Spatial Spread ($\sigma_x$)')
ax1.set_title("Position Space: The Wave Packet", fontsize=11, fontweight='bold')
ax1.set_xlabel("Position Domain [a.u.]")
ax1.set_ylabel("Probability Amplitude [a.u.]")
ax1.set_ylim(-1.2, 1.2)
ax1.legend(loc="upper right")
ax1.grid(True, alpha=0.3)


ax2.plot(k, momentum_distribution, color='#1f77b4', lw=2)
ax2.fill_between(k, 0, momentum_distribution, color='#1f77b4', alpha=0.1, label=r'Wavelength spread ($\sigma_p$)')
ax2.set_title("Momentum Space: The Wavelength Spectrum", fontsize=11, fontweight='bold')
ax2.set_xlabel("Momentum Domain [a.u.]")
ax2.set_ylabel("Relative Probability [a.u.]")
ax2.set_ylim(0, 1.2)
ax2.legend(loc="upper right")
ax2.grid(True, alpha=0.3)

plt.tight_layout()
st.pyplot(fig)
st.info(f"Current Status: Squeezing the spatial width forces the momentum spectrum to spread out across a wide range of wavelengths.")
