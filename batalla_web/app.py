=

import random
from dataclasses import dataclass
import streamlit as st

st.set_page_config(page_title="Batalla de Registros", page_icon="⚔️")


@dataclass
class Personaje:
    nombre: str      # texto
    clase: str       # texto
    nivel: int       # entero
    vida: int        # entero
    ataque: int      # entero
    critico: float   # decimal: probabilidad de golpe crítico (0 a 1)
    vivo: bool       # lógico: True si sigue en combate
    vida_max: int    # entero: sirve para dibujar la barra de vida



def nueva_partida():
    st.session_state.heroes = [
        Personaje("Arturo", "Guerrero", 3, 100, 20, 0.20, True, 100),
        Personaje("Luna",   "Maga",     3,  80, 28, 0.30, True,  80),
        Personaje("Kira",   "Arquera",  2,  90, 22, 0.40, True,  90),
    ]
    st.session_state.enemigos = [
        Personaje("Orco",      "Bestia",    2, 60, 14, 0.10, True, 60),
        Personaje("Esqueleto", "No muerto", 2, 45, 16, 0.20, True, 45),
        Personaje("Troll",     "Gigante",   3, 80, 11, 0.05, True, 80),
    ]
    st.session_state.turno = 1
    st.session_state.registro = []      # mensajes del combate


if "heroes" not in st.session_state:
    nueva_partida()

heroes = st.session_state.heroes
enemigos = st.session_state.enemigos

st.title("⚔️ Batalla de Registros")
st.caption("Fundamentos de Programación - ESPOCH - Grupo 5")


vivos_heroes = 0
for h in heroes:
    if h.vivo:
        vivos_heroes += 1

vivos_enemigos = 0
for e in enemigos:
    if e.vivo:
        vivos_enemigos += 1

juego_terminado = vivos_heroes == 0 or vivos_enemigos == 0


col1, col2 = st.columns(2)

with col1:
    st.subheader("Héroes")
    for h in heroes:
        estado = "" if h.vivo else " (derrotado)"
        st.write("**" + h.nombre + "** - " + h.clase + estado)
        st.progress(h.vida / h.vida_max, text="Vida: " + str(h.vida) + " / " + str(h.vida_max)
                    + " | Ataque: " + str(h.ataque))

with col2:
    st.subheader("Enemigos")
    for e in enemigos:
        estado = "" if e.vivo else " (derrotado)"
        st.write("**" + e.nombre + "** - " + e.clase + estado)
        st.progress(e.vida / e.vida_max, text="Vida: " + str(e.vida) + " / " + str(e.vida_max)
                    + " | Ataque: " + str(e.ataque))

st.divider()


if not juego_terminado:
    st.subheader("Turno " + str(st.session_state.turno))

    nombres_heroes = []
    for h in heroes:
        if h.vivo:
            nombres_heroes.append(h.nombre)
    nombres_enemigos = []
    for e in enemigos:
        if e.vivo:
            nombres_enemigos.append(e.nombre)

    elegido_h = st.selectbox("¿Qué héroe ataca?", nombres_heroes)
    elegido_e = st.selectbox("¿A qué enemigo atacas?", nombres_enemigos)

    if st.button("¡Atacar!", type="primary"):
        mensajes = []

        for h in heroes:
            if h.nombre == elegido_h:
                atacante = h
        for e in enemigos:
            if e.nombre == elegido_e:
                objetivo = e

        dano = atacante.ataque
        if random.random() < atacante.critico:     # golpe crítico: doble daño
            dano = dano * 2
            mensajes.append("¡GOLPE CRÍTICO!")
        objetivo.vida = objetivo.vida - dano
        mensajes.append(atacante.nombre + " ataca a " + objetivo.nombre
                        + " y causa " + str(dano) + " de daño.")
        if objetivo.vida <= 0:
            objetivo.vida = 0
            objetivo.vivo = False
            mensajes.append(objetivo.nombre + " ha sido derrotado.")

        for e in enemigos:
            if e.vivo:
                heroes_vivos = []
                for h in heroes:
                    if h.vivo:
                        heroes_vivos.append(h)
                if len(heroes_vivos) == 0:
                    break
                victima = random.choice(heroes_vivos)
                victima.vida = victima.vida - e.ataque
                mensajes.append(e.nombre + " ataca a " + victima.nombre
                                + " y causa " + str(e.ataque) + " de daño.")
                if victima.vida <= 0:
                    victima.vida = 0
                    victima.vivo = False
                    mensajes.append(victima.nombre + " ha sido derrotado.")

        st.session_state.registro = mensajes
        st.session_state.turno += 1
        st.rerun()      # vuelve a dibujar la pantalla con los datos nuevos


if len(st.session_state.registro) > 0:
    st.subheader("Último turno")
    for m in st.session_state.registro:
        st.write("• " + m)

if juego_terminado:
    if vivos_heroes > 0:
        st.success("¡VICTORIA! Los héroes ganaron en " + str(st.session_state.turno - 1) + " turnos.")
    else:
        st.error("DERROTA. Los enemigos ganaron.")

if st.button("Nueva partida"):
    nueva_partida()
    st.rerun()
