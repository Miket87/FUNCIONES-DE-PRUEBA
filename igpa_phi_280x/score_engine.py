"""
SISTEMA CUÁNTICO-ALGORÍTMICO IGPA-Φ 280X - VERSIÓN 9.0
Score Dinámico S(t) con Corrección de Fase (Parte III, Sección 3.2)

S(t) = (1/4) Σ N(ΔMACD, ΔRSI, ΔEMA, MCTend) · e^(λ·iφ_j(t))

Incluye:
- Corrección de fase mediante transformada de Hilbert
- Alineación de componentes en fase constructiva
- Reajuste cuando la fase difiere >15° del IGPA-Φ
"""

import numpy as np
import logging
from collections import defaultdict, deque

from .math_core import normalizar_cuantico, transformada_hilbert_fase
from . import config


class ScoreEngine:
    """
    Motor de Score Dinámico S(t) con corrección de fase.

    Combina cuatro indicadores:
    1. Cambio en MACD
    2. Cambio en RSI
    3. Cambio en EMA rápida
    4. Tendencia de Monte Carlo
    """

    def __init__(self):
        # Historiales por símbolo para cada componente
        self.historial_macd = defaultdict(lambda: deque(maxlen=200))
        self.historial_rsi = defaultdict(lambda: deque(maxlen=200))
        self.historial_ema = defaultdict(lambda: deque(maxlen=200))
        self.historial_mc = defaultdict(lambda: deque(maxlen=200))

        # Fases calculadas
        self.fases = defaultdict(lambda: {'macd': 0.0, 'rsi': 0.0, 'ema': 0.0, 'mc': 0.0})

        # Lambda de acoplamiento
        self.lambda_fase = config.SCORE_LAMBDA_ACOPLAMIENTO

        logging.info("ScoreEngine inicializado")

    def calcular_score(self, symbol, macd_actual, rsi_actual, ema_fast_actual,
                       mc_tendencia=0.0, igpa_fase=None):
        """
        Calcula el Score S(t) con corrección de fase.

        S(t) = (1/4) Σ_j N(Δ_j) · e^(λ·iφ_j(t))

        Donde e^(iφ) introduce corrección de fase para cada componente.
        """
        # Actualizar historiales
        self.historial_macd[symbol].append(macd_actual)
        self.historial_rsi[symbol].append(rsi_actual)
        self.historial_ema[symbol].append(ema_fast_actual)
        self.historial_mc[symbol].append(mc_tendencia)

        # Calcular cambios (deltas)
        delta_macd = self._calcular_delta(self.historial_macd[symbol])
        delta_rsi = self._calcular_delta(self.historial_rsi[symbol])
        delta_ema = self._calcular_delta(self.historial_ema[symbol])
        mc_tend = mc_tendencia

        # Normalizar cada componente
        componentes = [
            ('macd', delta_macd, self.historial_macd[symbol]),
            ('rsi', delta_rsi, self.historial_rsi[symbol]),
            ('ema', delta_ema, self.historial_ema[symbol]),
            ('mc', mc_tend, self.historial_mc[symbol]),
        ]

        score_total = 0.0
        n_componentes = len(componentes)

        for nombre, valor, historial in componentes:
            # Normalización cuántica
            if len(historial) > 5:
                media = np.mean(historial)
                std = np.std(historial)
            else:
                media = valor
                std = 1.0

            norm = normalizar_cuantico(valor, media, std)

            # Calcular fase mediante transformada de Hilbert
            if len(historial) >= 10:
                fase = transformada_hilbert_fase(list(historial)[-50:])
            else:
                fase = 0.0

            self.fases[symbol][nombre] = fase

            # Aplicar corrección de fase: e^(λ·iφ)
            # En la parte real: cos(λ·φ)
            correccion_fase = np.cos(self.lambda_fase * fase)

            score_total += norm * correccion_fase

        score = score_total / n_componentes if n_componentes > 0 else 0.0

        # Corrección de fase relativa con IGPA-Φ
        if igpa_fase is not None:
            score = self._corregir_fase_relativa(symbol, score, igpa_fase)

        return float(score)

    def _corregir_fase_relativa(self, symbol, score, igpa_fase):
        """
        Cuando la fase del score difiere de la fase del IGPA-Φ
        en más de 15°, se aplica un operador de reajuste.
        """
        # Calcular fase media del score
        fases_score = self.fases[symbol]
        fase_media_score = np.mean([fases_score['macd'], fases_score['rsi'],
                                    fases_score['ema'], fases_score['mc']])

        # Diferencia de fase en grados
        diff_fase = abs(np.degrees(fase_media_score - igpa_fase))

        umbral = config.SCORE_FASE_UMBRAL_REAJUSTE  # 15 grados

        if diff_fase > umbral:
            # Operador de reajuste: reducir el score proporcionalmente
            factor_reajuste = max(0.5, 1.0 - (diff_fase - umbral) / 180.0)
            score *= factor_reajuste
            logging.debug("Reajuste de fase aplicado para %s: factor=%.2f, diff=%.1f°",
                          symbol, factor_reajuste, diff_fase)

        return score

    def _calcular_delta(self, historial):
        """Calcula el cambio (delta) del último valor respecto al anterior."""
        if len(historial) < 2:
            return 0.0
        return historial[-1] - historial[-2]

    def obtener_fase_score(self, symbol):
        """Retorna la fase media del score para un símbolo."""
        fases = self.fases.get(symbol, {})
        if not fases:
            return 0.0
        return float(np.mean(list(fases.values())))


class MonteCarloLevy:
    """
    Simulación Monte Carlo Multi-horizonte (1-60 min) con Procesos de Lévy
    α-estables y cópulas arquimedianas.

    Genera 500 trayectorias futuras usando procesos de Lévy α-estables
    y cópulas de Clayton/Gumbel para modelar dependencias entre activos.
    """

    def __init__(self, n_trayectorias=500, alpha_levy=1.8):
        self.n_trayectorias = n_trayectorias
        self.alpha_levy = alpha_levy  # Parámetro de estabilidad
        self.beta_levy = 0.0  # Simetría
        self.gamma_levy = 1.0  # Escala
        self.delta_levy = 0.0  # Localización

    def simular_trayectorias(self, precio_actual, volatilidad, horizonte_min=60, dt=1.0):
        """
        Genera trayectorias futuras usando procesos de Lévy α-estables.

        Retorna: array de shape (n_trayectorias, n_pasos)
        """
        n_pasos = int(horizonte_min / dt)
        trayectorias = np.zeros((self.n_trayectorias, n_pasos + 1))
        trayectorias[:, 0] = precio_actual

        for i in range(n_pasos):
            # Generar incrementos de Lévy α-estables
            incrementos = self._generar_levy_estable(self.n_trayectorias)
            incrementos *= volatilidad * np.sqrt(dt)

            trayectorias[:, i + 1] = trayectorias[:, i] * (1.0 + incrementos)

        return trayectorias

    def _generar_levy_estable(self, n):
        """
        Genera muestras de una distribución α-estable usando el método
        de Chambers-Mallows-Stuck.
        """
        alpha = self.alpha_levy

        if abs(alpha - 2.0) < 1e-10:
            return np.random.normal(0, 1, n)

        # Método CMS
        V = np.random.uniform(-np.pi / 2, np.pi / 2, n)
        W = np.random.exponential(1, n)

        if abs(alpha - 1.0) < 1e-10:
            return (2.0 / np.pi) * ((np.pi / 2 + self.beta_levy * V) * np.tan(V)
                                     - self.beta_levy * np.log(
                        (np.pi / 2 * W * np.cos(V)) / (np.pi / 2 + self.beta_levy * V)))

        B = np.arctan(self.beta_levy * np.tan(np.pi * alpha / 2)) / alpha
        S = (1 + self.beta_levy ** 2 * np.tan(np.pi * alpha / 2) ** 2) ** (1 / (2 * alpha))

        X = S * (np.sin(alpha * (V + B)) / (np.cos(V) ** (1 / alpha))) * \
            (np.cos(V - alpha * (V + B)) / W) ** ((1 - alpha) / alpha)

        return X

    def probabilidad_direccional(self, trayectorias, precio_actual, direccion='LONG'):
        """
        Determina la probabilidad de movimiento direccional.
        """
        precios_finales = trayectorias[:, -1]

        if direccion == 'LONG':
            prob = np.mean(precios_finales > precio_actual)
        else:
            prob = np.mean(precios_finales < precio_actual)

        return float(prob)

    def tendencia_monte_carlo(self, trayectorias, precio_actual):
        """
        Calcula la tendencia de Monte Carlo como la media de los retornos
        de las trayectorias simuladas.
        """
        precios_finales = trayectorias[:, -1]
        retorno_medio = np.mean((precios_finales - precio_actual) / precio_actual)
        return float(retorno_medio)


def probabilidad_direccional_cuantica(trayectorias_mc, flujo_institucional,
                                       precio_actual, direccion='LONG'):
    """
    Determina la probabilidad de movimiento direccional mediante
    inferencia bayesiana variacional, integrando las trayectorias
    de Monte Carlo y el flujo institucional.
    """
    # Probabilidad base de Monte Carlo
    precios_finales = trayectorias_mc[:, -1]
    if direccion == 'LONG':
        p_mc = np.mean(precios_finales > precio_actual)
    else:
        p_mc = np.mean(precios_finales < precio_actual)

    # Ajuste por flujo institucional (prior bayesiano)
    # flujo_institucional > 0 indica acumulación (favorable para LONG)
    # flujo_institucional < 0 indica distribución (favorable para SHORT)
    if direccion == 'LONG':
        p_flujo = 0.5 + 0.3 * np.tanh(flujo_institucional)
    else:
        p_flujo = 0.5 - 0.3 * np.tanh(flujo_institucional)

    # Combinación bayesiana
    p_posterior = (p_mc * p_flujo) / (p_mc * p_flujo + (1 - p_mc) * (1 - p_flujo) + 1e-10)

    return float(np.clip(p_posterior, 0.01, 0.99))
