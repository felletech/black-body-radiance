import numpy as np
import matplotlib.pyplot as plt

# This script does some back of the envolope calculations for black body radiation, to get a sense of the scale of the photon fluxes at different temperatures and wavelengths.

# Physical constants (SI units)
h = 6.62607015e-34      # Planck constant (J s)
c = 2.99792458e8        # Speed of light (m/s)
k = 1.380649e-23        # Boltzmann constant (J/K)
hcoknm = 1.439e7        # h * c / k (nm K)
pi = np.pi

def photon_spectrum(wavelength_nm, T):
    """
    Spectral energy density.

    wavelength : meters
    T : Kelvin

    Returns:
        n_photons s^-1 m^-3 nm^-1 
    """

    exponent = hcoknm / (wavelength_nm * T)
    y = np.empty_like(exponent)
    mask = exponent > 600   
    y[mask] = 8 * pi * 1e27 * np.exp(-exponent[mask])
    y[~mask] = 8 * pi * 1e27 / (np.exp(exponent[~mask]) - 1)
    n = y / wavelength_nm**4

    return n


def energy_spectrum(wavelength_nm, T):
    """
    Spectral energy density.

    wavelength : meters
    T : Kelvin

    Returns:
        W str^-1 m^-3 nm^-1 
    """
    exponent = hcoknm / (wavelength_nm * T)
    y = np.empty_like(exponent)
    mask = exponent > 600 

    y[mask] = 8 * pi * 1e33 * h * c * np.exp(-exponent[mask])
    y[~mask] = 8 * pi * 1e33 * h * c / (np.exp(exponent[~mask]) - 1) 

    n = y / wavelength_nm**5
    return n

# Wavelength range: 100 nm to 1800 nm
wavelength_nm = np.linspace(100, 2000  , 5000)
# wavelength_m = wavelength_nm * 1e-9



temperatures = [300,250,200,150,100,50,20,10]


fig1, ax1 = plt.subplots(num="Spectrum")
fig2, ax2 = plt.subplots(num="Photon Flux")

for T in temperatures:
    flux = photon_spectrum(wavelength_nm, T)
    radiance = energy_spectrum(wavelength_nm, T)
    ax1.semilogy(wavelength_nm, flux, label=f"{T:,.0f} K")
    ax2.semilogy(wavelength_nm, radiance, label=f"{T:,.0f} K")



ax1.set_xlabel("Wavelength (nm)")
ax2.set_xlabel("Wavelength (nm)")
ax1.set_ylim([1e-100, 1e20])
ax2.set_ylim([1e-100, 1e20])
ax1.set_yticks([1e-100, 1e-90, 1e-80, 1e-70, 1e-60, 1e-50, 1e-40, 1e-30, 1e-20, 1e-10, 1e0, 1e10, 1e20])
ax2.set_yticks([1e-100, 1e-90, 1e-80, 1e-70, 1e-60, 1e-50, 1e-40, 1e-30, 1e-20, 1e-10, 1e0, 1e10, 1e20])
ax1.set_ylabel(r"Spectral photon flux density (photons $\,s^{-1}\,m^{-3}\,nm^{-1}$)")
ax2.set_ylabel(r"Spectral energy density ($W\,m^{-3}\,nm^{-1}$)")
# ax1.set_title("Black Body Radiation Spectra")
# ax2.set_title("Black Body Radiation Spectra")
ax1.grid(True)
ax2.grid(True)
ax1.legend()
ax2.legend()

plt.show()

