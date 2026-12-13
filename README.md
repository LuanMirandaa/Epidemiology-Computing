# Modelagem Matemática e Simulação Computacional da Tuberculose — SLITR

Projeto acadêmico de modelagem matemática e simulação computacional da dinâmica epidemiológica da tuberculose, utilizando o modelo compartimental SLITR e a linguagem Python.

## Sobre o projeto

O projeto representa a evolução da tuberculose em uma população hipotética por meio de cinco compartimentos epidemiológicos:

- **S (Suscetíveis):** indivíduos que ainda não foram infectados.
- **L (Latentes):** indivíduos infectados, mas sem doença ativa ou capacidade de transmissão.
- **I (Infectados):** indivíduos com tuberculose ativa e potencial de transmissão.
- **T (Tratamento):** indivíduos diagnosticados e em tratamento.
- **R (Recuperados):** indivíduos que concluíram o tratamento.

O fluxo epidemiológico considerado é:

`S → L → I → T → R`

## Objetivos

- Representar matematicamente a dinâmica da tuberculose.
- Implementar um sistema de equações diferenciais ordinárias.
- Simular a evolução dos compartimentos ao longo de 10 anos.
- Comparar dois cenários com diferentes velocidades de início do tratamento.
- Calcular e interpretar o número básico de reprodução (R₀).

## Modelo matemático

O modelo utiliza a força de infecção:

\[
\lambda(t)=\frac{\beta I(t)}{N(t)}
\]

A população total é calculada dinamicamente:

\[
N(t)=S(t)+L(t)+I(t)+T(t)+R(t)
\]

O sistema é composto pelas seguintes equações diferenciais:

\[
\frac{dS}{dt}=\mu N-\lambda S-\mu S
\]

\[
\frac{dL}{dt}=\lambda S-\sigma L-\mu L
\]

\[
\frac{dI}{dt}=\sigma L-\tau I-\mu I-\delta I
\]

\[
\frac{dT}{dt}=\tau I-\gamma T-\mu T
\]

\[
\frac{dR}{dt}=\gamma T-\mu R
\]

## Tecnologias utilizadas

- **Python:** linguagem de programação.
- **NumPy:** operações numéricas.
- **SciPy:** resolução das equações diferenciais por meio de `solve_ivp`, utilizando o método RK45.
- **Matplotlib:** geração e visualização dos gráficos.

## Parâmetros da simulação

| Parâmetro | Descrição | Valor |
|---|---|---|
| β | Taxa de transmissão | 0,03 |
| σ | Progressão da latência | 1/(2 × 365) |
| τ | Início do tratamento | 1/60 ou 1/20 |
| γ | Conclusão do tratamento | 1/180 |
| μ | Mortalidade natural | 1/(70 × 365) |
| δ | Mortalidade adicional | 0,0001 |

Condições iniciais:

- S(0) = 9700
- L(0) = 250
- I(0) = 30
- T(0) = 10
- R(0) = 10

População inicial: **10.000 indivíduos**.

## Cenários analisados

Foram realizadas duas simulações, mantendo os demais parâmetros constantes:

1. **Tratamento mais lento:** τ = 1/60 dia⁻¹.
2. **Tratamento mais rápido:** τ = 1/20 dia⁻¹.

As simulações abrangem um período de 3.650 dias (10 anos).

## Resultados

O projeto gera dois gráficos principais:

**1. Evolução dos compartimentos**

Apresenta a dinâmica dos cinco grupos epidemiológicos ao longo dos dez anos, considerando o cenário de tratamento mais lento.

**2. Comparação dos cenários**

Compara a evolução do número de indivíduos com tuberculose ativa nos dois cenários de tratamento.

Também são calculados o pico de indivíduos infectados, o momento de ocorrência desse pico, a quantidade de infectados ao final da simulação, a população total final e o número básico de reprodução (R₀).

## Número básico de reprodução (R₀)

Para a estrutura simplificada adotada, utiliza-se:

\[
R_0=\frac{\beta\sigma}{(\sigma+\mu)(\tau+\mu+\delta)}
\]

Os resultados aproximados são:

- Tratamento mais lento: R₀ ≈ 1,74.
- Tratamento mais rápido: R₀ ≈ 0,58.

## Como executar

1. Clone este repositório:

```bash
git clone https://github.com/LuanMirandaa/Epidemiology-Computing.git
```

2. Entre na pasta do projeto:

```bash
cd nome-do-projeto
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Execute o código:

```bash
python epidemiology.py
```

## Limitações

O modelo é uma representação simplificada da tuberculose. Não contempla reinfecção, recaída, abandono terapêutico, resistência medicamentosa, coinfecção pelo HIV ou diferenças demográficas e socioeconômicas.

Além disso, considera que o início do tratamento interrompe imediatamente a capacidade de transmissão.

**Importante:** todos os parâmetros utilizados são hipotéticos e possuem finalidade acadêmica e demonstrativa. Os resultados não constituem previsões epidemiológicas reais.

*Projeto desenvolvido para fins acadêmicos e educacionais.*
