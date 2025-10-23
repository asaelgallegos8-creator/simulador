# simulador_relatividad_web.py
# Versión con menú de experimentos - Ejecutar con:
# streamlit run simulador_relatividad_web.py

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import math

# --- Constantes físicas ---
c = 299792458.0  # m/s
G = 6.67430e-11  # constante gravitacional

# --- Funciones auxiliares ---
def lorentz_gamma(v):
    beta = abs(v) / c
    if beta >= 1.0:
        return float('inf')
    return 1.0 / math.sqrt(1 - beta**2)

def time_dilation(delta_t, v):
    gamma = lorentz_gamma(v)
    return delta_t / gamma

def length_contraction(L0, v):
    gamma = lorentz_gamma(v)
    return L0 / gamma

def relativistic_energy(m, v):
    gamma = lorentz_gamma(v)
    E_tot = gamma * m * c**2
    E_kin = (gamma - 1) * m * c**2
    return E_tot, E_kin

# --- Interfaz ---
st.set_page_config(page_title="Simulador Teoría de la Relatividad", layout="centered")
st.title("🌌 Simulador Interactivo: Teoría de la Relatividad")

st.markdown("""
Bienvenido al **Simulador Relativista**, una herramienta educativa que te permite experimentar
con los efectos más sorprendentes de la **Teoría de la Relatividad Especial** de Einstein.  
Selecciona un experimento para comenzar:
""")

# --- Menú principal ---
opcion = st.sidebar.radio(
    "Selecciona un experimento:",
    ["🕓 Dilatación del tiempo", "📏 Contracción de longitudes", "⚡ Energía relativista"]
)

# --- Experimento 1: Dilatación del tiempo ---
if opcion == "🕓 Dilatación del tiempo":
    st.header("🕓 Dilatación del tiempo")
    st.markdown("""
    Según Einstein, **el tiempo se dilata** (transcurre más lentamente) para los objetos que se mueven a grandes velocidades.
    A medida que te acercas a la velocidad de la luz, los segundos del viajero son mucho más largos comparados con los del observador en reposo.
    """)
    
    v_frac = st.slider("Velocidad (fracción de c)", 0.0, 0.99, 0.5, 0.01)
    delta_t = st.number_input("Intervalo de tiempo propio Δt (s)", 1.0, 1e8, 1000.0)
    
    v = v_frac * c
    gamma = lorentz_gamma(v)
    t_dil = time_dilation(delta_t, v)
    
    st.subheader("Resultados:")
    st.write(f"**Factor de Lorentz (γ):** {gamma:.6f}")
    st.write(f"**Tiempo medido por el observador en reposo:** {t_dil:.3e} s")
    st.write(f"El reloj en movimiento avanza **{t_dil/delta_t:.3f} veces más lento**.")
    
    st.subheader("📈 Gráfica: Dilatación temporal vs velocidad")
    v_vals = np.linspace(0, 0.999*c, 400)
    gamma_vals = [lorentz_gamma(vv) for vv in v_vals]
    fig, ax = plt.subplots()
    ax.plot(v_vals/c, gamma_vals)
    ax.set_xlabel("v / c")
    ax.set_ylabel("γ (Factor de Lorentz)")
    ax.set_title("Dilatación del tiempo")
    ax.grid(True)
    st.pyplot(fig)

# --- Experimento 2: Contracción de longitudes ---
elif opcion == "📏 Contracción de longitudes":
    st.header("📏 Contracción de longitudes")
    st.markdown("""
    Cuando un objeto se mueve a velocidades cercanas a **c**, su longitud en la dirección del movimiento **se contrae** para el observador externo.
    """)
    
    v_frac = st.slider("Velocidad (fracción de c)", 0.0, 0.99, 0.5, 0.01)
    L0 = st.number_input("Longitud propia L₀ (m)", 1.0, 1e6, 100.0)
    
    v = v_frac * c
    gamma = lorentz_gamma(v)
    L_contr = length_contraction(L0, v)
    
    st.subheader("Resultados:")
    st.write(f"**Factor de Lorentz (γ):** {gamma:.6f}")
    st.write(f"**Longitud observada en movimiento:** {L_contr:.3f} m")
    st.write(f"El objeto parece **{L_contr/L0:.3f} veces más corto**.")
    
    st.subheader("📉 Gráfica: Contracción de longitud vs velocidad")
    v_vals = np.linspace(0, 0.999*c, 400)
    L_vals = [length_contraction(L0, vv) for vv in v_vals]
    fig, ax = plt.subplots()
    ax.plot(v_vals/c, L_vals)
    ax.set_xlabel("v / c")
    ax.set_ylabel("Longitud observada (m)")
    ax.set_title("Contracción de longitudes")
    ax.grid(True)
    st.pyplot(fig)

# --- Experimento 3: Energía relativista ---
elif opcion == "⚡ Energía relativista":
    st.header("⚡ Energía relativista")
    st.markdown("""
    La energía total de una partícula aumenta enormemente con la velocidad debido al factor γ.
    Esto explica por qué **ningún objeto con masa puede alcanzar la velocidad de la luz**.
    """)
    
    v_frac = st.slider("Velocidad (fracción de c)", 0.0, 0.99, 0.5, 0.01)
    m = st.number_input("Masa del objeto (kg)", 1e-30, 1.0, 9.11e-31)
    
    v = v_frac * c
    gamma = lorentz_gamma(v)
    E_tot, E_kin = relativistic_energy(m, v)
    
    st.subheader("Resultados:")
    st.write(f"**Factor de Lorentz (γ):** {gamma:.6f}")
    st.write(f"**Energía total:** {E_tot:.3e} J")
    st.write(f"**Energía cinética:** {E_kin:.3e} J")
    st.write("🔸 Observa cómo la energía crece desproporcionadamente al acercarse a la velocidad de la luz.")
    
    st.subheader("📊 Gráfica: Energía cinética vs velocidad")
    v_vals = np.linspace(0, 0.999*c, 400)
    E_vals = [(lorentz_gamma(vv) - 1) * m * c**2 for vv in v_vals]
    fig, ax = plt.subplots()
    ax.plot(v_vals/c, E_vals)
    ax.set_xlabel("v / c")
    ax.set_ylabel("Energía cinética (J)")
    ax.set_title("Energía relativista")
    ax.grid(True)
    st.pyplot(fig)

st.markdown("---")
st.caption("💫 Simulador educativo — Teoría de la Relatividad © 2025")
