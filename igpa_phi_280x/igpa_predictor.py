"""
SISTEMA CUÁNTICO-ALGORÍTMICO IGPA-Φ 280X - VERSIÓN 9.0
Motor Predictivo IGPA-Φ (Parte III, Sección 3.1; Parte XII, Sección 12.5)

Índice Global de Predicción Adaptativa con campo cuántico de coherencia total.

Φ(t) = Σ λ_i * w_i(t) * N(x_i(t)) + λ * D^α(t)[...] + μ * E(t) * (1-H(t)) * cos(θ_VT(t))

Incluye:
- Normalización cuántica no lineal
- Derivada fraccional de orden variable con kernel de Mittag-Leffler
- Corrección energético-entrópica
- Fase volumen-tiempo
"""

import numpy as np
import logging
from collections import defaultdict, deque

from . import config
from .math_core import (
    normalizar_cuantico,
    derivada_fraccional_ml,
    calcular_alpha_dinamico,
    energia_senal_snap,
    entropia_renyi_direccional,
    calcular_cdr_phi,
    calcular_er,
    prueba_runs,
    transformada_hilbert_fase,
    fase_volumen_tiempo,
    calcular_confianza_global,
    valor_esperado_cuantico,
    FiltroKalmanBucy,
)


class IGPAPredictor:
    """
    Motor Predictivo IGPA-Φ (Índice Global de Predicción Adaptativa
    con campo cuántico de coherencia total).

    Calcula el índice predictivo integrando todos los indicadores
    y términos cuánticos.
    """

    def __init__(self):
        # Pesos adaptativos de los indicadores (se recalibran por gradiente)
        self.pesos = {
            'macd': 0.15,
            'rsi': 0.10,
            'ema_fast': 0.12,
            'ema_slow': 0.08,
            'bb_position': 0.10,
            'volume_ratio': 0.05,
            'deriv_fracc': 0.20,
            'energia': 0.12,
            'entropia': 0.08,
        }

        # Pesos del modelo base (anclaje mensual)
        self.pesos_base = dict(self.pesos)

        # Historial por indicador para normalización
        self.historial = defaultdict(lambda: deque(maxlen=config.NORMALIZACION_VENTANA_EMA))

        # Historial de precios por símbolo
        self.precios_historial = defaultdict(lambda: deque(maxlen=500))
        self.volumen_historial = defaultdict(lambda: deque(maxlen=500))

        # Historial de tiempos al TP para entropía de Rényi
        self.tiempos_tp_historial = defaultdict(lambda: deque(maxlen=500))

        # Coeficientes de acoplamiento dinámico
        self.lambda_acoplamiento = config.CONFIANZA_LAMBDA  # 0.15-0.25
        self.mu_acoplamiento = config.CONFIANZA_MU  # 0.15-0.25

        # Máximo IGPA histórico para normalización CDR
        self.max_igpa_historico = defaultdict(lambda: 1.0)

        # Filtro de Kalman para umbral de confianza
        self.kalman = FiltroKalmanBucy()

        logging.info("IGPAPredictor inicializado con %d indicadores", len(self.pesos))

    def calcular_indicadores_tecnicos(self, symbol, precios, volumenes):
        """
        Calcula los indicadores técnicos clásicos a partir de datos de mercado.
        """
        if len(precios) < 30:
            return None

        precios_arr = np.array(precios, dtype=np.float64)
        vol_arr = np.array(volumenes, dtype=np.float64) if volumenes else np.ones(len(precios))

        # MACD (12, 26, 9)
        ema12 = self._ema(precios_arr, 12)
        ema26 = self._ema(precios_arr, 26)
        macd_line = ema12 - ema26
        signal_line = self._ema_from_array(macd_line[-9:], 9) if len(macd_line) >= 9 else 0
        macd = macd_line[-1] - signal_line if isinstance(signal_line, (int, float)) else macd_line[-1]

        # RSI (14)
        rsi = self._rsi(precios_arr, 14)

        # EMA rápida (9) y lenta (21)
        ema_fast = self._ema(precios_arr, 9)
        ema_slow = self._ema(precios_arr, 21)

        # Bollinger Bands position
        bb_mid = np.mean(precios_arr[-20:])
        bb_std = np.std(precios_arr[-20:])
        bb_upper = bb_mid + 2 * bb_std
        bb_lower = bb_mid - 2 * bb_std
        bb_range = bb_upper - bb_lower
        bb_position = (precios_arr[-1] - bb_lower) / bb_range if bb_range > 0 else 0.5

        # Volume ratio
        vol_media = np.mean(vol_arr[-20:]) if len(vol_arr) >= 20 else np.mean(vol_arr)
        volume_ratio = vol_arr[-1] / vol_media if vol_media > 0 else 1.0

        return {
            'macd': float(macd),
            'rsi': float(rsi),
            'ema_fast': float(ema_fast),
            'ema_slow': float(ema_slow),
            'bb_position': float(bb_position),
            'volume_ratio': float(volume_ratio),
            'precio': float(precios_arr[-1]),
        }

    def calcular_igpa_phi(self, symbol, datos_actuales):
        """
        Cálculo del IGPA-Φ completo:

        Φ(t) = Σ λ_i * w_i(t) * N(x_i(t))
               + λ * D^α(t)[Σ w_i * N(x_i)]
               + μ * E(t) * (1-H(t)) * cos(θ_VT(t))
        """
        if datos_actuales is None:
            return 0.0

        # Calcular valores normalizados de cada indicador
        valores_norm = []
        indicadores_base = ['macd', 'rsi', 'ema_fast', 'ema_slow', 'bb_position', 'volume_ratio']

        for ind in indicadores_base:
            if ind not in datos_actuales:
                continue

            raw = datos_actuales[ind]
            peso = self.pesos.get(ind, 0.1)

            # Obtener estadísticas históricas
            hist = self.historial[f"{symbol}_{ind}"]
            if len(hist) > 1:
                media = np.mean(hist)
                std = np.std(hist)
            else:
                media = raw
                std = 1.0

            # Normalización cuántica no lineal
            norm = normalizar_cuantico(raw, media, std)
            valores_norm.append(peso * norm)

            # Actualizar historial
            hist.append(raw)

        # Suma ponderada base
        base = sum(valores_norm) if valores_norm else 0.0

        # Término de memoria fraccional (derivada fraccional con Mittag-Leffler)
        precio_hist = list(self.precios_historial[symbol])
        if len(precio_hist) >= 5:
            deriv = derivada_fraccional_ml(precio_hist[-50:])
        else:
            deriv = 0.0

        # Energía y entropía actuales
        E = datos_actuales.get('energia', 0.0)
        H = datos_actuales.get('entropia', 0.3)

        # Fase volumen-tiempo
        vol_hist = list(self.volumen_historial[symbol])
        if len(vol_hist) >= 10:
            theta_vt = fase_volumen_tiempo(vol_hist[-50:])
        else:
            theta_vt = 0.0

        # IGPA-Φ completo
        igpa = (base
                + self.lambda_acoplamiento * deriv
                + self.mu_acoplamiento * E * (1.0 - H) * np.cos(theta_vt))

        # Actualizar máximo histórico
        if abs(igpa) > self.max_igpa_historico[symbol]:
            self.max_igpa_historico[symbol] = abs(igpa)

        return float(igpa)

    def evaluar_cuantico_completo(self, symbol, precios, volumenes, retornos_recientes=None):
        """
        Evaluación cuántica completa de un activo.
        Retorna: (igpa_phi, score, p_tp, eta, energia, entropia, cdr)
        """
        # Actualizar historiales
        if precios:
            for p in precios[-10:]:
                self.precios_historial[symbol].append(p)
        if volumenes:
            for v in volumenes[-10:]:
                self.volumen_historial[symbol].append(v)

        # Calcular indicadores técnicos
        indicadores = self.calcular_indicadores_tecnicos(symbol, precios, volumenes)
        if indicadores is None:
            return 0.0, 0.0, 0.5, 30.0, 0.0, 0.5, 0.0

        # Calcular energía
        energia = energia_senal_snap(precios[-10:]) if len(precios) >= 7 else 0.0

        # Calcular entropía
        tiempos_tp = list(self.tiempos_tp_historial[symbol])
        entropia = entropia_renyi_direccional(tiempos_tp) if len(tiempos_tp) >= 5 else 0.3

        # Agregar energía y entropía a los datos
        indicadores['energia'] = energia
        indicadores['entropia'] = entropia

        # Calcular IGPA-Φ
        igpa_phi = self.calcular_igpa_phi(symbol, indicadores)

        # Calcular ER
        er = calcular_er(precios) if len(precios) >= 21 else 0.5

        # Calcular CDR-Φ
        if retornos_recientes is None:
            retornos_recientes = np.diff(np.log(np.array(precios[-21:]) + 1e-10)).tolist() if len(precios) >= 21 else []

        cdr = calcular_cdr_phi(
            energia, entropia, igpa_phi,
            self.max_igpa_historico[symbol],
            retornos_recientes, er
        )

        # Probabilidad de TP (estimación basada en CDR y energía)
        p_tp = self._estimar_probabilidad_tp(igpa_phi, energia, entropia, cdr)

        # ETA (tiempo estimado al TP en minutos)
        eta = self._estimar_eta(energia, entropia, cdr)

        return igpa_phi, 0.0, p_tp, eta, energia, entropia, cdr

    def _estimar_probabilidad_tp(self, igpa_phi, energia, entropia, cdr):
        """
        Estima la probabilidad de alcanzar el TP basándose en las métricas cuánticas.
        """
        # Componente de señal
        senal = min(1.0, abs(igpa_phi))

        # Componente de energía-entropía
        ee = energia / (1.0 + entropia) if entropia < 1.0 else 0.0
        ee = min(1.0, ee)

        # Componente de coherencia
        cdr_norm = min(1.0, cdr / 5.0)

        # Probabilidad combinada
        p = 0.4 * senal + 0.3 * ee + 0.3 * cdr_norm
        return float(np.clip(p, 0.1, 0.99))

    def _estimar_eta(self, energia, entropia, cdr):
        """
        Estima el tiempo al TP en minutos.
        Mayor energía y coherencia → menor tiempo.
        """
        if energia < 1e-10:
            return 60.0

        # Base: inversamente proporcional a la energía
        eta_base = 30.0 / (1.0 + energia)

        # Ajuste por entropía (más entropía → más tiempo)
        eta = eta_base * (1.0 + entropia)

        # Ajuste por coherencia (más coherencia → menos tiempo)
        if cdr > 0:
            eta = eta / (1.0 + 0.1 * cdr)

        return float(np.clip(eta, 0.5, 60.0))

    def actualizar_pesos(self, nuevos_pesos):
        """
        Actualiza los pesos con regularización por divergencia
        respecto al modelo base mensual.
        pesos_finales = 0.85 * pesos_online + 0.15 * pesos_base
        """
        for key in self.pesos:
            if key in nuevos_pesos:
                online = nuevos_pesos[key]
                base = self.pesos_base.get(key, online)
                self.pesos[key] = (config.PESOS_ONLINE_RATIO * online +
                                   config.PESOS_BASE_RATIO * base)

    def registrar_tiempo_tp(self, symbol, tiempo_minutos):
        """Registra el tiempo que tardó en alcanzar el TP."""
        self.tiempos_tp_historial[symbol].append(tiempo_minutos)

    def guardar_modelo_base(self):
        """Guarda los pesos actuales como modelo base."""
        self.pesos_base = dict(self.pesos)
        logging.info("Modelo base guardado con pesos: %s", self.pesos_base)

    def cargar_modelo_base(self, pesos):
        """Carga pesos del modelo base."""
        self.pesos_base = dict(pesos)

    # ===== Utilidades de indicadores técnicos =====

    @staticmethod
    def _ema(precios, periodo):
        """Calcula EMA (Exponential Moving Average)."""
        if len(precios) < periodo:
            return float(np.mean(precios))
        alpha = 2.0 / (periodo + 1)
        ema = precios[0]
        for p in precios[1:]:
            ema = alpha * p + (1 - alpha) * ema
        return float(ema)

    @staticmethod
    def _ema_from_array(arr, periodo):
        """Calcula EMA desde un array."""
        if len(arr) == 0:
            return 0.0
        alpha = 2.0 / (periodo + 1)
        ema = arr[0]
        for val in arr[1:]:
            ema = alpha * val + (1 - alpha) * ema
        return float(ema)

    @staticmethod
    def _rsi(precios, periodo=14):
        """Calcula RSI (Relative Strength Index)."""
        if len(precios) < periodo + 1:
            return 50.0

        deltas = np.diff(precios)
        gains = np.where(deltas > 0, deltas, 0)
        losses = np.where(deltas < 0, -deltas, 0)

        avg_gain = np.mean(gains[-periodo:])
        avg_loss = np.mean(losses[-periodo:])

        if avg_loss < 1e-10:
            return 100.0

        rs = avg_gain / avg_loss
        rsi = 100.0 - (100.0 / (1.0 + rs))
        return float(rsi)
