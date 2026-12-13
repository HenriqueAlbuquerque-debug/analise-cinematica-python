"""
Cinemática de um lançamento oblíquo (sem resistência do ar).

Calcula e plota trajetória, posição, velocidade e grandezas-chave
(tempo de voo, altura máxima e alcance).

Equações (x horizontal, y vertical para cima):
    x(t)  = x0 + v0*cos(theta)*t
    y(t)  = y0 + v0*sin(theta)*t - (1/2)*g*t^2
    vx(t) = v0*cos(theta)
    vy(t) = v0*sin(theta) - g*t
"""

from __future__ import annotations

from dataclasses import dataclass

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure

# --------------------------------------------------------------------------- #
# Constantes
# --------------------------------------------------------------------------- #
G = 9.81  # aceleração da gravidade [m/s^2]
DPI = 150
GRID_ALPHA = 0.3


# --------------------------------------------------------------------------- #
# Modelo de dados
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class Lancamento:
    """Parâmetros de entrada do lançamento."""

    v0: float                 # velocidade inicial [m/s]
    angulo_graus: float       # ângulo com a horizontal [graus]
    x0: float = 0.0           # posição horizontal inicial [m]
    y0: float = 0.0           # altura inicial [m]
    n_pontos: int = 300       # resolução da série temporal

    def __post_init__(self) -> None:
        if self.v0 < 0:
            raise ValueError("v0 deve ser >= 0.")
        if self.y0 < 0:
            raise ValueError("y0 deve ser >= 0 (lançamento acima do solo).")

    @property
    def v0x(self) -> float:
        return self.v0 * np.cos(np.radians(self.angulo_graus))

    @property
    def v0y(self) -> float:
        return self.v0 * np.sin(np.radians(self.angulo_graus))


@dataclass(frozen=True)
class Resultado:
    """Séries temporais e grandezas-chave do lançamento."""

    params: Lancamento
    t: np.ndarray
    x: np.ndarray
    y: np.ndarray
    vx: np.ndarray
    vy: np.ndarray
    t_voo: float      # tempo de voo [s]
    h_max: float      # altura máxima [m]
    x_h_max: float    # posição x da altura máxima [m]
    alcance: float    # alcance horizontal [m]

    @property
    def v(self) -> np.ndarray:
        """Módulo da velocidade [m/s]."""
        return np.hypot(self.vx, self.vy)


# --------------------------------------------------------------------------- #
# Cálculo
# --------------------------------------------------------------------------- #
def simular(p: Lancamento) -> Resultado:
    """Calcula a trajetória completa a partir dos parâmetros."""
    # Tempo de voo: raiz positiva de y(t) = 0
    t_voo = (p.v0y + np.sqrt(p.v0y**2 + 2 * G * p.y0)) / G

    # Altura máxima: se o lançamento é para baixo, o máximo é o ponto inicial
    t_subida = max(p.v0y / G, 0.0)
    h_max = p.y0 + p.v0y * t_subida - 0.5 * G * t_subida**2

    t = np.linspace(0.0, t_voo, p.n_pontos)
    x = p.x0 + p.v0x * t
    y = p.y0 + p.v0y * t - 0.5 * G * t**2

    return Resultado(
        params=p,
        t=t,
        x=x,
        y=y,
        vx=np.full_like(t, p.v0x),
        vy=p.v0y - G * t,
        t_voo=t_voo,
        h_max=h_max,
        x_h_max=p.x0 + p.v0x * t_subida,
        alcance=x[-1] - p.x0,
    )


# --------------------------------------------------------------------------- #
# Plotagem
# --------------------------------------------------------------------------- #
def _formatar_eixo(ax: Axes, titulo: str, xlabel: str, ylabel: str) -> None:
    ax.set_title(titulo)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(alpha=GRID_ALPHA)


def _finalizar(fig: Figure, salvar_em: str | None) -> Figure:
    fig.tight_layout()
    if salvar_em:
        fig.savefig(salvar_em, dpi=DPI)
    return fig


def _plotar_trajetoria(ax: Axes, r: Resultado) -> None:
    p = r.params
    ax.plot(r.x, r.y, color="tab:blue")
    _formatar_eixo(
        ax,
        f"Trajetória (v0 = {p.v0} m/s, ângulo = {p.angulo_graus}°)",
        "x [m]",
        "y [m]",
    )
    ax.set_ylim(bottom=0)
    ax.annotate(
        f"h_max = {r.h_max:.2f} m",
        xy=(r.x_h_max, r.h_max),
        xytext=(10, -25), textcoords="offset points",
        arrowprops=dict(arrowstyle="->"),
    )
    ax.annotate(
        f"alcance = {r.alcance:.2f} m",
        xy=(r.x[-1], 0),
        xytext=(-110, 25), textcoords="offset points",
        arrowprops=dict(arrowstyle="->"),
    )


def _plotar_posicao_tempo(ax: Axes, r: Resultado) -> None:
    ax.plot(r.t, r.x, label="x(t)")
    ax.plot(r.t, r.y, label="y(t)")
    _formatar_eixo(ax, "Posição em função do tempo", "t [s]", "posição [m]")
    ax.legend()


def plotar(r: Resultado, salvar_em: str | None = None) -> Figure:
    """Trajetória y(x) e posição em função do tempo."""
    fig, (ax_traj, ax_pos) = plt.subplots(1, 2, figsize=(12, 4.5))
    _plotar_trajetoria(ax_traj, r)
    _plotar_posicao_tempo(ax_pos, r)
    return _finalizar(fig, salvar_em)


def comparar_angulos(
    v0: float,
    angulos: tuple[float, ...] = (15, 30, 45, 60, 75),
    salvar_em: str | None = None,
) -> Figure:
    """Compara trajetórias para vários ângulos (45° dá o maior alcance)."""
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for ang in angulos:
        r = simular(Lancamento(v0, ang))
        ax.plot(r.x, r.y, label=f"{ang}° (alcance {r.alcance:.1f} m)")
    _formatar_eixo(ax, f"Efeito do ângulo de lançamento (v0 = {v0} m/s)",
                   "x [m]", "y [m]")
    ax.set_ylim(bottom=0)
    ax.legend()
    return _finalizar(fig, salvar_em)


# --------------------------------------------------------------------------- #
# Execução
# --------------------------------------------------------------------------- #
def imprimir_resumo(r: Resultado) -> None:
    print(f"Tempo de voo : {r.t_voo:.3f} s")
    print(f"Altura máx.  : {r.h_max:.3f} m")
    print(f"Alcance      : {r.alcance:.3f} m")


def main() -> None:
    V0 = 25.0       # m/s
    ANGULO = 45.0   # graus

    resultado = simular(Lancamento(V0, ANGULO))
    imprimir_resumo(resultado)

    plotar(resultado, salvar_em="lancamento_trajetoria.png")
    comparar_angulos(V0, salvar_em="lancamento_angulos.png")
    plt.show()


if __name__ == "__main__":
    main()