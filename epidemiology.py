
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# ==========================================
# 1. PARAMETROS DO MODELO
# ==========================================

beta = 0.03
sigma = 1 / (2 * 365)
gamma = 1 / 180

mu = 1 / (70 * 365)
delta = 0.0001

# ==========================================
# 2. MODELO SLITR
# ==========================================

def modelo(t, y, tau):

    S, L, I, T, R = y

    # Populacao total variavel
    N = S + L + I + T + R

    # Forca de infeccao
    lambda_inf = beta * I / N

    # Equacoes diferenciais
    dS = mu * N - lambda_inf * S - mu * S

    dL = lambda_inf * S - sigma * L - mu * L

    dI = sigma * L - tau * I - mu * I - delta * I

    dT = tau * I - gamma * T - mu * T

    dR = gamma * T - mu * R

    return [dS, dL, dI, dT, dR]


# ==========================================
# 3. CONDICOES INICIAIS
# ==========================================

S0 = 9700
L0 = 250
I0 = 30
T0 = 10
R0 = 10

y0 = [S0, L0, I0, T0, R0]

# ==========================================
# 4. SIMULACAO
# ==========================================

tempo = np.linspace(0, 3650, 1000)

def simular(taxa_tratamento):

    solucao = solve_ivp(
        modelo,
        [0, 3650],
        y0,
        args=(taxa_tratamento,),
        t_eval=tempo,
        method="RK45"
    )

    if not solucao.success:
        raise RuntimeError(solucao.message)

    return solucao.y


# Cenario 1: tratamento mais lento
resultado_normal = simular(1 / 60)

# Cenario 2: tratamento mais rapido
resultado_rapido = simular(1 / 20)


# ==========================================
# 5. GRAFICO DOS COMPARTIMENTOS
# ==========================================

nomes = [
    "Suscetiveis",
    "Latentes",
    "Infectados",
    "Em tratamento",
    "Recuperados"
]

plt.figure(figsize=(11, 6))

for i, nome in enumerate(nomes):
    plt.plot(
        tempo / 365,
        resultado_normal[i],
        label=nome
    )

plt.title("Modelo SLITR - Tuberculose")
plt.xlabel("Tempo (anos)")
plt.ylabel("Numero de individuos")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig("grafico_compartimentos.png", dpi=300)
plt.show()


# ==========================================
# 6. COMPARACAO DOS CENARIOS
# ==========================================

plt.figure(figsize=(11, 6))

plt.plot(
    tempo / 365,
    resultado_normal[2],
    label="Tratamento mais lento"
)

plt.plot(
    tempo / 365,
    resultado_rapido[2],
    label="Tratamento mais rapido"
)

plt.title("Impacto do tratamento na tuberculose")
plt.xlabel("Tempo (anos)")
plt.ylabel("Numero de infectados")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig("grafico_comparacao.png", dpi=300)
plt.show()


# ==========================================
# 7. RESULTADOS
# ==========================================

for nome, resultado in [
    ("Tratamento mais lento", resultado_normal),
    ("Tratamento mais rapido", resultado_rapido)
]:

    pico = np.max(resultado[2])
    ano_pico = tempo[np.argmax(resultado[2])] / 365

    print("\n", nome)
    print("Pico de infectados:", round(pico, 2))
    print("Ano do pico:", round(ano_pico, 2))
    print("Infectados no final:", round(resultado[2, -1], 2))

    print("Populacao total final:",
          round(np.sum(resultado[:, -1]), 2))


# ==========================================
# 8. NUMERO BASICO DE REPRODUCAO
# ==========================================

def calcular_r0(tau):

    return (
        beta * sigma /
        ((sigma + mu) * (tau + mu + delta))
    )


print("\nNUMERO BASICO DE REPRODUCAO")

print("Tratamento mais lento:",
      round(calcular_r0(1 / 60), 2))

print("Tratamento mais rapido:",
      round(calcular_r0(1 / 20), 2))
