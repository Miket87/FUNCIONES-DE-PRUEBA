"""
SISTEMA CUÁNTICO-ALGORÍTMICO IGPA-Φ 280X - VERSIÓN 9.0
Detector de Régimen Mejorado (Parte II, Sección 2.2)

Clasifica el régimen de mercado en 7 categorías:
- caos
- hipervolatilidad
- lateral_severo
- lateral_suave
- normal
- favorable
- optimo

Incluye transición suave entre regímenes con filtro de suavizado exponencial.
"""

import numpy as np
import time
import logging
import threading

from . import config


def clasificar_fase_sistema(coherencia_base, entropia_base, drift_corregido,
                            drawdown_actual, volatilidad_media, er, max_run):
    """
    Clasifica la fase del sistema evaluando métricas globales:
    - E_media (energía media)
    - H_media (entropía media)
    - CDR-Φ global (coherencia)
    - Volatilidad media
    - Drawdown
    - Efficiency Ratio (ER)
    - Prueba de runs (longitud de rachas)

    Retorna una de las 7 categorías de régimen.
    """
    # ===== CAOS =====
    # Spreads enormes, ausencia de liquidez, drawdown extremo
    if drawdown_actual > config.DRAWDOWN_MAX_PERMITIDO:
        return "caos"
    if entropia_base > 0.8 and coherencia_base < 1.5:
        return "caos"
    if volatilidad_media > 0.20 and entropia_base > 0.6 and coherencia_base < 2.0:
        return "caos"

    # ===== HIPERVOLATILIDAD =====
    # Volatilidad extrema pero con algo de estructura
    if volatilidad_media > 0.12 and entropia_base > 0.45:
        return "hipervolatilidad"
    if volatilidad_media > 0.15:
        return "hipervolatilidad"

    # ===== LATERAL SEVERO =====
    # ER muy bajo, runs cortos, poca energía
    if er < 0.10 and max_run < 3:
        return "lateral_severo"
    if er < 0.08 and coherencia_base < 2.5:
        return "lateral_severo"

    # ===== LATERAL SUAVE =====
    # ER bajo pero no extremo
    if er < config.ER_LATERALIDAD_UMBRAL and max_run < 5:
        return "lateral_suave"
    if er < 0.20 and coherencia_base < 2.8:
        return "lateral_suave"

    # ===== ÓPTIMO =====
    # Condiciones ideales: alta coherencia, baja entropía, buena tendencia
    if (coherencia_base > 4.0 and entropia_base < 0.20 and
            er > 0.6 and volatilidad_media > 0.03 and volatilidad_media < 0.10 and
            drawdown_actual < 0.10):
        return "optimo"

    # ===== FAVORABLE =====
    # Buenas condiciones pero no perfectas
    if (coherencia_base > 3.2 and entropia_base < 0.30 and
            er > 0.4 and volatilidad_media > 0.02 and volatilidad_media < 0.12 and
            drawdown_actual < 0.15):
        return "favorable"

    # ===== NORMAL =====
    # Condiciones estándar de operación
    return "normal"


class DetectorDeRegimenMejorado:
    """
    Detector de régimen que evalúa cada minuto las métricas globales
    y clasifica el régimen con transición suave.

    Incluye:
    - Filtro de suavizado exponencial (τ = 30 minutos)
    - Detección de lateralidad severa y suave
    - Integración con ER y prueba de runs
    """

    def __init__(self):
        self.regimen_actual = "normal"
        self.regimen_anterior = "normal"
        self.timestamp_cambio = time.time()
        self.parametros_suavizados = {}
        self.historial_regimenes = []
        self.tau = config.REGIMEN_SUAVIZADO_TAU  # 30 minutos en segundos

        # Mapeo numérico para suavizado
        self._regimen_a_num = {
            "caos": 0, "hipervolatilidad": 1, "lateral_severo": 2,
            "lateral_suave": 3, "normal": 4, "favorable": 5, "optimo": 6
        }
        self._num_a_regimen = {v: k for k, v in self._regimen_a_num.items()}

        # Parámetros operativos por régimen
        self.ops_por_activo = config.OPS_POR_ACTIVO
        self.leverage_max = config.LEVERAGE_MAX
        self.cdr_min = config.CDR_PHI_MIN

        logging.info("DetectorDeRegimenMejorado inicializado")

    def evaluar(self, coherencia, entropia, drift, drawdown,
                volatilidad, er, max_run):
        """
        Evalúa las métricas y determina el régimen actual.
        Aplica transición suave entre regímenes.
        """
        nuevo_regimen = clasificar_fase_sistema(
            coherencia, entropia, drift, drawdown, volatilidad, er, max_run
        )

        # Transición suave: filtro de suavizado exponencial
        ahora = time.time()
        dt = ahora - self.timestamp_cambio

        if nuevo_regimen != self.regimen_actual:
            # Verificar si ha pasado suficiente tiempo para confirmar el cambio
            alpha_suavizado = 1.0 - np.exp(-dt / self.tau)

            if alpha_suavizado > 0.5:  # Más del 50% de confianza en el cambio
                self.regimen_anterior = self.regimen_actual
                self.regimen_actual = nuevo_regimen
                self.timestamp_cambio = ahora
                self.historial_regimenes.append({
                    "regimen": nuevo_regimen,
                    "timestamp": ahora,
                    "coherencia": coherencia,
                    "entropia": entropia,
                    "er": er,
                    "volatilidad": volatilidad
                })
                logging.info("Régimen confirmado: %s → %s (α=%.2f)",
                             self.regimen_anterior, nuevo_regimen, alpha_suavizado)

        return self.regimen_actual

    def obtener_parametros_operativos(self):
        """
        Retorna los parámetros operativos para el régimen actual.
        """
        return {
            "regimen": self.regimen_actual,
            "ops_por_activo": self.ops_por_activo.get(self.regimen_actual, 7),
            "leverage_max": self.leverage_max.get(self.regimen_actual, 70),
            "cdr_min": self.cdr_min.get(self.regimen_actual, 3.0),
            "precision_esperada": config.PRECISION_ESPERADA.get(self.regimen_actual, 0.90),
        }

    def en_regimen_riesgo(self):
        """Verifica si el régimen actual es de riesgo."""
        return self.regimen_actual in ["caos", "hipervolatilidad", "lateral_severo"]

    def en_regimen_favorable(self):
        """Verifica si el régimen actual es favorable u óptimo."""
        return self.regimen_actual in ["favorable", "optimo"]

    def obtener_factor_multiplicador(self):
        """
        Retorna el factor multiplicador de operaciones según régimen.
        """
        factores = {
            "caos": 0.0,
            "hipervolatilidad": 0.3,
            "lateral_severo": 0.3,
            "lateral_suave": 0.5,
            "normal": 1.0,
            "favorable": 1.4,
            "optimo": 2.0
        }
        return factores.get(self.regimen_actual, 1.0)


def detector_regimen_loop(runtime, cache):
    """
    Hilo que ejecuta el detector de régimen cada minuto.
    Actualiza el OmegaRuntime con el régimen detectado.
    """
    detector = DetectorDeRegimenMejorado()
    logging.info("Hilo detector_regimen_loop iniciado")

    while True:
        try:
            # Obtener métricas del cache
            coherencia = runtime.coherencia_global
            entropia = runtime.entropia_global
            drift = runtime.drift_global
            drawdown = runtime.drawdown_actual
            volatilidad = runtime.volatilidad_media
            er = runtime.er_global
            max_run = runtime.max_run_global

            regimen = detector.evaluar(
                coherencia, entropia, drift, drawdown,
                volatilidad, er, max_run
            )

            # Actualizar runtime
            runtime.fase_sistema = regimen

            # Verificar si se debe activar modo cuarentena
            if regimen == "caos":
                runtime.acceptar_nuevas_operaciones = False
            elif regimen in ["lateral_severo", "hipervolatilidad"]:
                runtime.acceptar_nuevas_operaciones = True  # Con restricciones
            else:
                runtime.acceptar_nuevas_operaciones = True

            time.sleep(60)  # Evaluar cada minuto

        except Exception as e:
            logging.error("Error en detector_regimen_loop: %s", e)
            time.sleep(5)
