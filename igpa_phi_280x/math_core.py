"""
SISTEMA CUÁNTICO-ALGORÍTMICO IGPA-Φ 280X - VERSIÓN 9.0
Fundamentos Matemáticos Avanzados (Parte III)

Incluye:
- Normalización cuántica no lineal (3.1.1)
- Derivada fraccional de orden variable con kernel de Mittag-Leffler (3.1.2)
- Energía direccional con snap y crackle (3.3)
- Entropía de Rényi direccional (3.4)
- CDR-Φ extendida con factor de régimen (3.5)
- Efficiency Ratio y prueba de runs (3.6)
- Filtro de Kalman-Bucy cuántico (3.7)
- Confianza global y apalancamiento (3.8)
- Valor esperado cuántico (3.9)
- Factor de Riesgo Sistémico SRF (3.10)
"""

import numpy as np
from scipy import signal as scipy_signal
from scipy.special import gamma as gamma_func
from collections import deque
import logging

from . import config


# ===================================================================
# 3.1.1 NORMALIZACIÓN CUÁNTICA NO LINEAL
# ===================================================================
def normalizar_cuantico(x, media_hist, std_hist, delta=None):
    """
    Normalización cuántica no lineal que combina tanh (acotación)
    con término sinusoidal (microestructuras).

    N(x) = tanh((x - μ_x) / σ_x) + δ * sin(2π * x / λ_x)

    Donde:
    - μ_x: media móvil exponencial del indicador
    - σ_x: desviación estándar móvil
    - δ: factor de amplitud sinusoidal (típicamente 0.05)
    - λ_x: longitud de onda adaptativa = 2σ_x
    """
    if delta is None:
        delta = config.NORMALIZACION_DELTA

    if std_hist < 1e-10:
        return 0.0

    tanh_part = np.tanh((x - media_hist) / std_hist)
    lambda_x = 2.0 * std_hist + 1e-10
    sin_part = delta * np.sin(2.0 * np.pi * x / lambda_x)

    return float(tanh_part + sin_part)


# ===================================================================
# 3.1.2 DERIVADA FRACCIONAL CON KERNEL DE MITTAG-LEFFLER
# ===================================================================
def mittag_leffler(alpha, beta, z, n_terms=50):
    """
    Función de Mittag-Leffler de dos parámetros:
    E_{α,β}(z) = Σ_{k=0}^{∞} z^k / Γ(αk + β)

    Truncada a n_terms para eficiencia computacional.
    """
    result = 0.0
    for k in range(n_terms):
        denom = gamma_func(alpha * k + beta)
        if abs(denom) < 1e-300:
            continue
        term = (z ** k) / denom
        result += term
        if abs(term) < 1e-15:
            break
    return result


def calcular_alpha_dinamico(f_hist, ventana_vol=5, ventana_ref=1440):
    """
    α(t) se ajusta dinámicamente según la volatilidad:
    α(t) = 0.5 + 0.3 * tanh((σ(t)/σ_ref - 1) + 0.1 * dσ/dt)

    - σ(t): volatilidad realizada en últimos 5 minutos
    - σ_ref: volatilidad de referencia a largo plazo (media 24h)
    - dσ/dt: derivada de la volatilidad
    """
    if len(f_hist) < ventana_vol + 1:
        return 0.5

    retornos = np.diff(np.log(np.array(f_hist[-ventana_vol - 1:]) + 1e-10))
    sigma_t = np.std(retornos) if len(retornos) > 1 else 0.01

    if len(f_hist) >= ventana_ref:
        retornos_ref = np.diff(np.log(np.array(f_hist[-ventana_ref:]) + 1e-10))
        sigma_ref = np.std(retornos_ref) if len(retornos_ref) > 1 else 0.01
    else:
        sigma_ref = sigma_t

    if sigma_ref < 1e-10:
        sigma_ref = 1e-10

    # Derivada de la volatilidad (diferencias finitas)
    if len(f_hist) > ventana_vol * 2:
        retornos_prev = np.diff(np.log(np.array(f_hist[-2 * ventana_vol - 1:-ventana_vol]) + 1e-10))
        sigma_prev = np.std(retornos_prev) if len(retornos_prev) > 1 else sigma_t
        d_sigma = sigma_t - sigma_prev
    else:
        d_sigma = 0.0

    alpha = 0.5 + 0.3 * np.tanh((sigma_t / sigma_ref - 1.0) + 0.1 * d_sigma)
    alpha = np.clip(alpha, config.DERIVADA_FRACCIONAL_ALPHA_MIN,
                    config.DERIVADA_FRACCIONAL_ALPHA_MAX)
    return float(alpha)


def derivada_fraccional_ml(f_hist, alpha_func=None, dt=1.0, kappa=None):
    """
    Aproximación numérica de la derivada fraccional con kernel de Mittag-Leffler.

    D^α(t)[f] ≈ Σ_k w_k * Δf_k

    Donde los pesos w_k incorporan el kernel de Mittag-Leffler para
    capturar memoria larga y transiciones suaves.

    f_hist: lista de valores [f(t-n), ..., f(t)]
    alpha_func: función que retorna alpha(t) basado en f_hist
    """
    if kappa is None:
        kappa = config.DERIVADA_FRACCIONAL_KAPPA

    if len(f_hist) < 3:
        return 0.0

    if alpha_func is None:
        alpha = calcular_alpha_dinamico(f_hist)
    else:
        alpha = alpha_func(f_hist)

    n = len(f_hist)
    max_terms = min(n - 1, 50)  # Limitar para eficiencia

    pesos = []
    for k in range(max_terms):
        # Peso con kernel de Mittag-Leffler
        power_term = (k + 1) ** (-alpha)
        ml_term = mittag_leffler(alpha, 1.0 - alpha, -kappa * (k + 1) ** alpha, n_terms=20)
        peso = power_term * ml_term
        pesos.append(peso)

    pesos = np.array(pesos)
    suma_pesos = np.sum(np.abs(pesos))
    if suma_pesos < 1e-15:
        return 0.0
    pesos = pesos / suma_pesos

    # Diferencias hacia atrás
    diffs = np.diff(f_hist[-(max_terms + 1):])
    if len(diffs) > len(pesos):
        diffs = diffs[-len(pesos):]
    elif len(pesos) > len(diffs):
        pesos = pesos[:len(diffs)]

    deriv = np.sum(pesos * diffs)
    return float(deriv / (dt ** alpha))


# ===================================================================
# 3.3 ENERGÍA DIRECCIONAL CON SNAP Y CRACKLE
# ===================================================================
def energia_senal_snap(precios, dt=1.0):
    """
    Calcula la energía direccional incluyendo derivadas hasta 5° orden:
    E(t) = v² + a² + j² + s² + c²

    Donde:
    - v(t) = dP/dt (velocidad)
    - a(t) = d²P/dt² (aceleración)
    - j(t) = d³P/dt³ (jerk)
    - s(t) = d⁴P/dt⁴ (snap)
    - c(t) = d⁵P/dt⁵ (crackle)

    Las derivadas se estiman mediante diferencias finitas de orden superior
    sobre una serie de precios suavizada (filtro de Savitzky-Golay).
    """
    if len(precios) < 7:
        return 0.0

    precios_arr = np.array(precios, dtype=np.float64)

    # Suavizar con Savitzky-Golay si hay suficientes puntos
    if len(precios_arr) >= 7:
        try:
            precios_suav = scipy_signal.savgol_filter(precios_arr, min(7, len(precios_arr)), 3)
        except Exception:
            precios_suav = precios_arr
    else:
        precios_suav = precios_arr

    p = precios_suav

    # Velocidad (1ª derivada)
    v = (p[-1] - p[-2]) / dt

    # Aceleración (2ª derivada)
    if len(p) >= 3:
        a = (p[-1] - 2 * p[-2] + p[-3]) / (dt ** 2)
    else:
        a = 0.0

    # Jerk (3ª derivada)
    if len(p) >= 4:
        j = (p[-1] - 3 * p[-2] + 3 * p[-3] - p[-4]) / (dt ** 3)
    else:
        j = 0.0

    # Snap (4ª derivada)
    if len(p) >= 5:
        s = (p[-1] - 4 * p[-2] + 6 * p[-3] - 4 * p[-4] + p[-5]) / (dt ** 4)
    else:
        s = 0.0

    # Crackle (5ª derivada)
    if len(p) >= 6:
        c = (p[-1] - 5 * p[-2] + 10 * p[-3] - 10 * p[-4] + 5 * p[-5] - p[-6]) / (dt ** 5)
    else:
        c = 0.0

    energia = v ** 2 + a ** 2 + j ** 2 + s ** 2 + c ** 2
    return float(energia)


def energia_multihorizonte(precios_1m, precios_5m):
    """
    Calcula energía en múltiples horizontes temporales para SL/TP fractal.
    E_H1: energía en horizonte de 1 minuto
    E_H2: energía en horizonte de 5 minutos
    """
    e_h1 = energia_senal_snap(precios_1m)
    e_h2 = energia_senal_snap(precios_5m)
    return e_h1, e_h2


# ===================================================================
# 3.4 ENTROPÍA DE RÉNYI DIRECCIONAL
# ===================================================================
def entropia_renyi(distribucion, q):
    """
    Entropía de Rényi de orden q:
    H_q = (1/(1-q)) * log(Σ p_i^q)

    Para q → 1, converge a la entropía de Shannon.
    """
    distribucion = np.array(distribucion, dtype=np.float64)
    distribucion = distribucion[distribucion > 0]

    if len(distribucion) == 0:
        return 0.0

    distribucion = distribucion / np.sum(distribucion)

    if abs(q - 1.0) < 1e-10:
        # Caso Shannon
        return float(-np.sum(distribucion * np.log(distribucion + 1e-15)))

    suma_pq = np.sum(distribucion ** q)
    if suma_pq < 1e-15:
        return 0.0

    return float((1.0 / (1.0 - q)) * np.log(suma_pq + 1e-15))


def entropia_renyi_direccional(tiempos_tp, n_bins=60):
    """
    Calcula la entropía de Rényi direccional basada en la distribución
    de tiempos hasta alcanzar el TP.

    Se usa el promedio de q=0.5 (colas gruesas) y q=2 (diversificación).

    La distribución P_TP(h) se actualiza con kernel de Parzen
    (ventana deslizante de 500 operaciones similares).
    """
    if len(tiempos_tp) < 5:
        return 0.3  # Valor por defecto con incertidumbre moderada

    tiempos = np.array(tiempos_tp, dtype=np.float64)

    # Crear histograma con kernel de Parzen (KDE simplificado)
    bins = np.linspace(0, max(tiempos.max(), 60), n_bins + 1)
    hist, _ = np.histogram(tiempos, bins=bins, density=True)
    hist = hist + 1e-10  # Evitar ceros
    hist = hist / np.sum(hist)

    # Entropía de Rényi con q=0.5 (sensible a colas)
    h_colas = entropia_renyi(hist, config.ENTROPIA_RENYI_Q_COLAS)

    # Entropía de Rényi con q=2 (sensible a diversificación)
    h_div = entropia_renyi(hist, config.ENTROPIA_RENYI_Q_DIVERSIFICACION)

    # Promedio ponderado
    h_total = 0.5 * h_colas + 0.5 * h_div

    # Normalizar a [0, 1]
    h_max = np.log(n_bins)
    if h_max > 0:
        h_total = h_total / h_max

    return float(np.clip(h_total, 0.0, 1.0))


# ===================================================================
# 3.5 CDR-Φ EXTENDIDA CON FACTOR DE RÉGIMEN
# ===================================================================
def calcular_cdr_phi(energia, entropia, igpa_phi, max_igpa, retornos_recientes, er):
    """
    Coherencia Direccional CDR-Φ extendida:

    CDR-Φ(t) = [E(t)/(1+H(t))] * (1 + |Φ(t)|/max|Φ|) * peso_reg(t) * ER_factor(t)

    Donde:
    - E(t)/(1+H(t)): ratio energía-entropía (señal-ruido)
    - (1 + |Φ(t)|/max|Φ|): amplificación por señal fuerte
    - peso_reg(t): ajuste por régimen usando skewness y kurtosis
    - ER_factor(t): factor de eficiencia
    """
    # Ratio energía-entropía
    ratio_eh = energia / (1.0 + entropia)

    # Factor de amplificación IGPA
    if max_igpa > 0:
        factor_igpa = 1.0 + abs(igpa_phi) / max_igpa
    else:
        factor_igpa = 1.0 + abs(igpa_phi)

    # Peso por régimen (skewness y kurtosis)
    if len(retornos_recientes) >= 10:
        from scipy.stats import skew, kurtosis
        sk = skew(retornos_recientes)
        kurt = kurtosis(retornos_recientes)
        peso_reg = np.clip(1.0 - 0.3 * abs(sk) - 0.1 * kurt,
                           config.CDR_PHI_PESO_REG_MIN,
                           config.CDR_PHI_PESO_REG_MAX)
    else:
        peso_reg = 1.0

    # Factor de eficiencia
    er_factor = max(0.5, min(1.5, er / config.CDR_PHI_ER_REF))

    cdr = ratio_eh * factor_igpa * peso_reg * er_factor
    return float(cdr)


# ===================================================================
# 3.6 EFFICIENCY RATIO Y PRUEBA DE RUNS
# ===================================================================
def calcular_er(precios, N=None):
    """
    Efficiency Ratio: mide la eficiencia del movimiento del precio.
    ER = |P(t) - P(t-N)| / Σ|P(i) - P(i-1)|

    ER cercano a 1 = tendencia fuerte
    ER cercano a 0 = lateralidad
    """
    if N is None:
        N = config.ER_PERIODOS

    if len(precios) < N + 1:
        return 0.5

    precios_arr = np.array(precios, dtype=np.float64)

    movimiento_direccional = abs(precios_arr[-1] - precios_arr[-N - 1])
    movimiento_total = np.sum(np.abs(np.diff(precios_arr[-N - 1:])))

    if movimiento_total < 1e-15:
        return 0.5

    return float(movimiento_direccional / movimiento_total)


def prueba_runs(velas, ventana=None):
    """
    Analiza la longitud máxima de rachas de velas consecutivas
    del mismo signo en las últimas 'ventana' velas.

    Si max_run < 3, indica lateralidad extrema.
    """
    if ventana is None:
        ventana = config.RUNS_VENTANA

    if len(velas) < 2:
        return 0

    signos = np.sign(np.array(velas[-ventana:]))
    max_run = 1
    current_run = 1

    for i in range(1, len(signos)):
        if signos[i] == signos[i - 1] and signos[i] != 0:
            current_run += 1
            max_run = max(max_run, current_run)
        else:
            current_run = 1

    return max_run


# ===================================================================
# 3.7 FILTRO DE KALMAN-BUCY CUÁNTICO
# ===================================================================
class FiltroKalmanBucy:
    """
    Filtro de Kalman-Bucy para actualizar el umbral de confianza TH(t).

    TH(t) se actualiza continuamente incorporando la precisión reciente:
    - Acc_real(t): precisión media de las últimas 20 operaciones
    - R: varianza de la observación (ruido)
    - Q: varianza del proceso
    - P(t): covarianza del error de estimación
    """

    def __init__(self, th_inicial=None, R=None, Q=None):
        self.th = th_inicial or config.KALMAN_TH_INICIAL
        self.R = R or config.KALMAN_R
        self.Q = Q or config.KALMAN_Q
        self.P = 0.1  # Covarianza inicial del error

    def actualizar(self, acc_real):
        """
        Actualiza el umbral con una nueva observación de precisión.
        """
        # Predicción
        th_pred = self.th
        P_pred = self.P + self.Q

        # Ganancia de Kalman
        K = P_pred / (P_pred + self.R)

        # Actualización
        self.th = th_pred + K * (acc_real - th_pred)
        self.P = (1.0 - K) * P_pred

        # Acotar el umbral
        self.th = float(np.clip(self.th, 0.5, 0.99))
        return self.th

    def obtener_umbral(self):
        return self.th


# ===================================================================
# 3.8 CONFIANZA GLOBAL
# ===================================================================
def calcular_confianza_global(igpa_phi, score, entropia, cdr_phi):
    """
    Confianza β(t) = 0.5 * (|Φ(t)| + |S(t)|) * (1 - H(t)/H_max) * CDR-Φ(t)^0.2

    Determina el nivel de confianza para ajustar el apalancamiento.
    """
    h_max = config.ENTROPIA_MAX
    if h_max < 1e-10:
        h_max = 0.5

    fuerza_senal = 0.5 * (abs(igpa_phi) + abs(score))
    penalizacion_entropia = 1.0 - entropia / h_max
    factor_cdr = cdr_phi ** 0.2 if cdr_phi > 0 else 0.0

    beta = fuerza_senal * penalizacion_entropia * factor_cdr
    return float(np.clip(beta, 0.0, 1.0))


# ===================================================================
# 3.9 VALOR ESPERADO CUÁNTICO CON COSTES Y SLIPPAGE
# ===================================================================
def valor_esperado_cuantico(p_tp, tp_neto, sl_neto, costo_total, slippage_esp):
    """
    E[R] = P_TP * (TP_neto - slippage) - (1 - P_TP) * (|SL_neto| + slippage) - C_tot

    La operación se ejecuta solo si E[R] > 0 y E[R] > 3 × C_tot.
    """
    ganancia_esperada = p_tp * (tp_neto - slippage_esp)
    perdida_esperada = (1.0 - p_tp) * (abs(sl_neto) + slippage_esp)
    ve = ganancia_esperada - perdida_esperada - costo_total
    return float(ve)


# ===================================================================
# 3.10 FACTOR DE RIESGO SISTÉMICO (SRF)
# ===================================================================
def calcular_srf(matrix_corr_1h, matrix_corr_4h, matrix_corr_24h, vix_sim):
    """
    Factor de Riesgo Sistémico:
    SRF = (0.5*ρ_1h + 0.3*ρ_4h + 0.2*ρ_24h) * (1 + VIX_sim)

    Donde ρ son las correlaciones medias absolutas entre pares de activos.
    VIX_sim es proxy de volatilidad global.

    Ajuste de exposición:
    - SRF < 0.4: exposición normal (100%)
    - 0.4 ≤ SRF < 0.7: exposición reducida (60%)
    - 0.7 ≤ SRF < 0.85: exposición al 30%
    - SRF ≥ 0.85: cuarentena total
    """
    def media_corr_abs(matrix):
        if matrix is None or matrix.size == 0:
            return 0.0
        n = matrix.shape[0]
        if n < 2:
            return 0.0
        indices = np.triu_indices(n, k=1)
        return float(np.mean(np.abs(matrix[indices])))

    rho_1h = media_corr_abs(matrix_corr_1h)
    rho_4h = media_corr_abs(matrix_corr_4h)
    rho_24h = media_corr_abs(matrix_corr_24h)

    srf = (0.5 * rho_1h + 0.3 * rho_4h + 0.2 * rho_24h) * (1.0 + vix_sim)
    return float(np.clip(srf, 0.0, 1.0))


def obtener_factor_exposicion_srf(srf):
    """
    Retorna el factor de exposición según el SRF.
    """
    if srf < config.SRF_EXPOSURE_THRESHOLDS[0]:
        return config.SRF_EXPOSURE_FACTORS[0]  # 1.0
    elif srf < config.SRF_EXPOSURE_THRESHOLDS[1]:
        return config.SRF_EXPOSURE_FACTORS[1]  # 0.6
    elif srf < config.SRF_EXPOSURE_THRESHOLDS[2]:
        return config.SRF_EXPOSURE_FACTORS[2]  # 0.3
    else:
        return config.SRF_EXPOSURE_FACTORS[3]  # 0.0 (cuarentena)


# ===================================================================
# COSTES OPERATIVOS (Parte IV)
# ===================================================================
def calcular_costo_total(notional, leverage, t_horas):
    """
    C_tot = (C_fijo + funding_rate * L * t_h) * V

    Donde:
    - C_fijo = 0.0006 (apertura + cierre taker)
    - funding_rate = 0.00001 por hora
    - L = apalancamiento
    - t_h = tiempo en horas
    - V = notional (valor de la posición)
    """
    c_fijo = config.COSTE_FIJO_APERTURA_CIERRE
    funding = config.FUNDING_RATE_HORA * leverage * t_horas
    c_total = (c_fijo + funding) * notional
    return float(c_total)


def umbral_rentabilidad_minima(leverage, eta_minutos):
    """
    Umbral mínimo de rentabilidad para que una operación sea viable.
    Exige 3 veces el coste total estimado.
    """
    coste_por_minuto = config.FUNDING_RATE_HORA * leverage / 60.0
    coste_fijo = config.COSTE_FIJO_APERTURA_CIERRE
    coste_total_estimado = coste_fijo + coste_por_minuto * eta_minutos
    return float(config.VALOR_ESPERADO_MINIMO_FACTOR * coste_total_estimado)


# ===================================================================
# TRANSFORMADA DE HILBERT (para corrección de fase)
# ===================================================================
def transformada_hilbert_fase(serie):
    """
    Calcula la fase instantánea de una serie temporal
    usando la transformada de Hilbert.
    """
    if len(serie) < 4:
        return 0.0

    serie_arr = np.array(serie, dtype=np.float64)
    serie_arr = serie_arr - np.mean(serie_arr)

    analitica = scipy_signal.hilbert(serie_arr)
    fase = np.angle(analitica[-1])
    return float(fase)


def fase_volumen_tiempo(volumen_serie):
    """
    Calcula la fase entre volumen y tiempo mediante
    transformada de Hilbert sobre el flujo de volumen.
    θ_VT(t)
    """
    return transformada_hilbert_fase(volumen_serie)
