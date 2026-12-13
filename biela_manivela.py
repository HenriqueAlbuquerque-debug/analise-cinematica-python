"""
Cinemática do mecanismo biela-manivela (pistão em linha, sem excentricidade).

Dados: raio da manivela r, comprimento da biela l e rotação constante n [rpm].
Calcula posição, velocidade e aceleração do pistão em função do ângulo
(e do tempo) usando as equações exatas.

Equações (θ = ângulo da manivela medido a partir do PMS):
    s       = sqrt(l² - r² sin²θ)
    x       = r cosθ + s
    dx/dθ   = -r sinθ - r² sinθ cosθ / s
    d²x/dθ² = -r cosθ - r² [ cos2θ / s + r² sin²θ cos²θ / s³ ]
    v = ω · dx/dθ        a = ω² · d²x/dθ²      (ω constante)
"""

from dataclasses import dataclass

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.figure import Figure


# --------------------------------------------------------------------------
# Modelo de dados
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class Mecanismo:
    """Parâmetros geométricos e de operação do mecanismo."""

    r: float    # raio da manivela [m]
    l: float    # comprimento da biela [m]
    rpm: float  # rotação da manivela [rpm]

    def __post_init__(self):
        if self.l <= self.r:
            raise ValueError("A biela deve ser maior que o raio da manivela (l > r).")

    @property
    def omega(self) -> float:
        """Velocidade angular [rad/s]."""
        return 2 * np.pi * self.rpm / 60.0

    @property
    def curso_teorico(self) -> float:
        """Curso esperado do pistão [m]."""
        return 2 * self.r


@dataclass(frozen=True)
class Resultado:
    """Resultados da cinemática durante uma volta completa."""

    t: np.ndarray            # tempo [s]
    theta_graus: np.ndarray  # ângulo da manivela [graus]
    x: np.ndarray            # posição do pistão [m]
    v: np.ndarray            # velocidade [m/s]
    a: np.ndarray            # aceleração [m/s²]

    @property
    def curso(self) -> float:
        """Curso calculado [m] (deve ser igual a 2r)."""
        return self.x.max() - self.x.min()

    @property
    def v_max(self) -> float:
        return np.abs(self.v).max()

    @property
    def a_max(self) -> float:
        return np.abs(self.a).max()


# --------------------------------------------------------------------------
# Cálculo
# --------------------------------------------------------------------------
def calcular_cinematica(mec: Mecanismo, n_pontos: int = 721) -> Resultado:
    """Cinemática do pistão durante uma volta completa da manivela."""
    r, l, omega = mec.r, mec.l, mec.omega

    theta = np.linspace(0, 2 * np.pi, n_pontos)
    sen, cos = np.sin(theta), np.cos(theta)

    s = np.sqrt(l**2 - (r * sen) ** 2)
    x = r * cos + s

    dx_dth = -r * sen - (r**2 * sen * cos) / s
    d2x_dth2 = -r * cos - r**2 * (
        np.cos(2 * theta) / s + (r**2 * sen**2 * cos**2) / s**3
    )

    return Resultado(
        t=theta / omega,
        theta_graus=np.degrees(theta),
        x=x,
        v=omega * dx_dth,
        a=omega**2 * d2x_dth2,
    )


# --------------------------------------------------------------------------
# Gráficos
# --------------------------------------------------------------------------
def _salvar(fig: Figure, caminho: str | None) -> None:
    fig.tight_layout()
    if caminho:
        fig.savefig(caminho, dpi=150)


def plotar_cinematica(res: Resultado, salvar_em: str | None = None) -> Figure:
    """Posição, velocidade e aceleração em função do ângulo da manivela."""
    fig, (ax_x, ax_v, ax_a) = plt.subplots(3, 1, figsize=(9, 9), sharex=True)
    ang = res.theta_graus

    ax_x.plot(ang, res.x * 1000, color="tab:blue")
    ax_x.set_ylabel("Posição x [mm]")
    ax_x.set_title("Cinemática do pistão no mecanismo biela-manivela")

    ax_v.plot(ang, res.v, color="tab:green")
    ax_v.set_ylabel("Velocidade [m/s]")

    ax_a.plot(ang, res.a, color="tab:red")
    ax_a.set_ylabel("Aceleração [m/s²]")
    ax_a.set_xlabel("Ângulo da manivela θ [graus]  (0° = PMS)")
    ax_a.set_xticks(range(0, 361, 60))

    for ax in (ax_x, ax_v, ax_a):
        ax.grid(alpha=0.3)
    for ax in (ax_v, ax_a):  # linha de zero só onde há inversão de sinal
        ax.axhline(0, color="k", lw=0.5)

    _salvar(fig, salvar_em)
    return fig


def plotar_posicao_tempo(res: Resultado, salvar_em: str | None = None) -> Figure:
    """Posição do pistão em função do tempo (1 volta)."""
    fig, ax = plt.subplots(figsize=(8, 4))

    ax.plot(res.t * 1000, res.x * 1000)
    ax.set_title("Posição do pistão ao longo do tempo (1 volta)")
    ax.set_xlabel("t [ms]")
    ax.set_ylabel("x [mm]")
    ax.grid(alpha=0.3)

    _salvar(fig, salvar_em)
    return fig


# --------------------------------------------------------------------------
# Execução
# --------------------------------------------------------------------------
def imprimir_resumo(mec: Mecanismo, res: Resultado) -> None:
    print(f"Curso do pistão   : {res.curso * 1000:.1f} mm "
          f"(esperado: {mec.curso_teorico * 1000:.1f} mm)")
    print(f"Velocidade máxima : {res.v_max:.2f} m/s")
    print(f"Aceleração máxima : {res.a_max:.0f} m/s²")


def main() -> None:
    mec = Mecanismo(
        r=0.045,  # raio da manivela [m]  (curso = 2r = 90 mm)
        l=0.150,  # comprimento da biela [m]
        rpm=3000,
    )

    res = calcular_cinematica(mec)
    imprimir_resumo(mec, res)

    plotar_cinematica(res, salvar_em="biela_manivela_cinematica.png")
    plotar_posicao_tempo(res, salvar_em="biela_manivela_posicao_tempo.png")
    plt.show()


if __name__ == "__main__":
    main()