"""
SISTEMA CUÁNTICO-ALGORÍTMICO IGPA-Φ 280X - VERSIÓN 9.0
OmegaRuntime - Singleton de Estado Global (Parte XII, Sección 12.3)

Clase singleton que mantiene el estado global del sistema:
- Balance y drawdown
- Posiciones abiertas
- Fase del sistema y airbag
- Variables de aprendizaje y checkpoints
- Sistema spot y comunicaciones
"""

import threading
import time
import logging
from datetime import datetime, timedelta
from collections import deque

from . import config


class Posicion:
    """Representa una posición abierta en el sistema."""

    def __init__(self, symbol, side, leverage, size, precio_entrada,
                 igpa_phi, score, energia, entropia, cdr, tp, sl):
        self.symbol = symbol
        self.side = side  # 'LONG' o 'SHORT'
        self.leverage = leverage
        self.size = size
        self.precio_entrada = precio_entrada
        self.igpa_in = igpa_phi
        self.score_in = score
        self.energia_in = energia
        self.entropia_in = entropia
        self.cdr = cdr
        self.tp = tp
        self.sl = sl
        self.stop_actual = sl if side == 'LONG' else sl
        self.abierta = True
        self.timestamp_apertura = time.time()
        self.timestamp_apertura_dt = datetime.utcnow()
        self.ve = 0.0  # Valor esperado
        self.eta = 0.0  # Tiempo estimado al TP en minutos
        self.hilo_salida = None
        self.resultado_pct = 0.0
        self.resultado_usdt = 0.0
        self.razon_cierre = ""
        self.slippage_real = 0.0
        self.duracion_us = 0

    def cerrar(self, precio_cierre, razon):
        """Cierra la posición y calcula resultado."""
        self.abierta = False
        self.razon_cierre = razon
        duracion = time.time() - self.timestamp_apertura
        self.duracion_us = int(duracion * 1e6)

        if self.side == 'LONG':
            self.resultado_pct = (precio_cierre - self.precio_entrada) / self.precio_entrada
        else:
            self.resultado_pct = (self.precio_entrada - precio_cierre) / self.precio_entrada

        self.resultado_pct *= self.leverage
        self.resultado_usdt = self.resultado_pct * self.size * self.precio_entrada

        return {
            "symbol": self.symbol,
            "side": self.side.lower(),
            "leverage": self.leverage,
            "igpa_phi_in": self.igpa_in,
            "score_in": self.score_in,
            "energia_in": self.energia_in,
            "entropia_in": self.entropia_in,
            "cdr_phi_in": self.cdr,
            "tp_dyn": self.tp,
            "sl_dyn": self.sl,
            "duration_us": self.duracion_us,
            "result_pct": self.resultado_pct,
            "result_usdt": self.resultado_usdt,
            "exit_reason": razon,
            "slippage_real": self.slippage_real,
            "timestamp": self.timestamp_apertura_dt.isoformat(),
        }


class OmegaRuntime:
    """
    Singleton que mantiene el estado global del sistema IGPA-Φ 280X.
    Actúa como el sistema nervioso central que conecta todos los módulos.
    """
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._initialized = False
            return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self._initialized = True

        # ===== Estado financiero =====
        self.balance_total = config.CAPITAL_INICIAL
        self.balance_maximo = config.CAPITAL_INICIAL
        self.drawdown_actual = 0.0
        self.drawdown_maximo_historico = 0.0

        # ===== Posiciones =====
        self.posiciones_abiertas = []
        self.posiciones_lock = threading.Lock()
        self.hilos_salida = []

        # ===== Fase del sistema y airbag (Parte X) =====
        self.fase_sistema = "normal"
        self.fase_anterior = "normal"
        self.fase_timestamp = datetime.utcnow()
        self.activar_cobertura = False
        self.airbag_activado = False
        self.ultima_activacion_airbag = None
        self.acceptar_nuevas_operaciones = True

        # ===== Régimen suavizado =====
        self.regimen_suavizado = {}  # Parámetros suavizados
        self.regimen_timestamp_cambio = time.time()

        # ===== Métricas globales =====
        self.coherencia_global = 0.0
        self.entropia_global = 0.0
        self.energia_global = 0.0
        self.drift_global = 0.0
        self.volatilidad_media = 0.0
        self.er_global = 0.5
        self.max_run_global = 10
        self.srf = 0.0

        # ===== Aprendizaje (Parte VII, VIII) =====
        self.modelo_base_weights = None
        self.pesos_actuales = None
        self.ultimo_freeze = None
        self.en_freeze = False
        self.modo_enfriamiento = False
        self.checkpoints = deque(maxlen=7)  # Últimos 7 días
        self.mejor_checkpoint = None
        self.ventana_operaciones = deque(maxlen=2000)
        self.contador_operaciones = 0
        self.ultimo_enfriamiento = 0

        # ===== Calendario macro (Parte II, Sección 2.5) =====
        self.calendario_macro = []
        self.proximo_evento_macro = None

        # ===== Sistema spot (Parte XV) =====
        self.balance_inicial_ciclo = config.CAPITAL_INICIAL
        self.utilidad_ciclo = 0.0
        self.monto_a_transferir = 0.0
        self.sistema_spot_activo = False
        self.hilo_spot = None
        self.balance_spot = 0.0

        # ===== Comunicaciones HF-Spot (Parte XXI) =====
        self.comunicacion_activa = False
        self.ultimo_heartbeat_recibido = None
        self.modo_aislado = False
        self.buffer_mensajes_enviados = deque(maxlen=config.BUFFER_MENSAJES_MAX)
        self.buffer_mensajes_recibidos = deque(maxlen=config.BUFFER_MENSAJES_MAX)
        self.idempotency_ledger = {}

        # ===== Multi-exchange (Parte XVI) =====
        self.exchange_activo = 'binance'
        self.estado_exchanges = {}

        # ===== Protocolo de pánico (Parte XVIII) =====
        self.modo_panico = None  # None, 'precaucion', 'panico', 'lockdown'
        self.panico_timestamp = None

        # ===== Modo avión (Parte XIX) =====
        self.modo_avion = False
        self.modo_avion_timestamp = None
        self.reinicios_recientes = deque(maxlen=20)

        # ===== Monitor de salud del edge (Parte I) =====
        self.sharpe_movil = deque(maxlen=config.SHARPE_VENTANA_DIAS)
        self.profit_factor_movil = deque(maxlen=config.PROFIT_FACTOR_VENTANA_OPS)
        self.correlacion_igpa_resultado = deque(maxlen=100)
        self.dias_sharpe_bajo = 0
        self.dias_profit_factor_bajo = 0
        self.dias_correlacion_baja = 0
        self.rejuvenecimiento_activo = False

        # ===== Watchdog (Parte I) =====
        self.hilos_activos = {}
        self.reinicios_contenedores = {}

        # ===== Estadísticas globales (Parte XIII) =====
        self.stats = {
            "aciertos": 0,
            "fallos": 0,
            "tp_prom": deque(maxlen=1000),
            "sl_prom": deque(maxlen=1000),
            "r_medio": deque(maxlen=1000),
            "energia_prom": deque(maxlen=1000),
            "entropia_prom": deque(maxlen=1000),
            "cdr_prom": deque(maxlen=1000),
            "veces_airbag": 0,
        }

        # ===== Drawdown severo (Parte VI, Sección 6.3) =====
        self.drawdown_severo_activo = False
        self.drawdown_severo_timestamp = None

        # ===== Planificación táctica diaria (Parte XXII) =====
        self.plan_tactico_diario = None
        self.ultimo_plan_tactico = None

        # ===== Memoria multianual (Parte XVII) =====
        self.banco_regimenes = []
        self.modelo_ultra_largo = None
        self.regimen_no_visto = False

        logging.info("OmegaRuntime inicializado - Capital: %.2f USDT", config.CAPITAL_INICIAL)

    def actualizar_fase(self, coherencia, entropia, drift, drawdown,
                        volatilidad, er, max_run):
        """Actualiza la fase del sistema usando el detector de régimen."""
        from .regime_detector import clasificar_fase_sistema
        nueva_fase = clasificar_fase_sistema(
            coherencia, entropia, drift, drawdown, volatilidad, er, max_run
        )

        if nueva_fase != self.fase_sistema:
            self.fase_anterior = self.fase_sistema
            self.fase_timestamp = datetime.utcnow()
            logging.info("Cambio de régimen: %s → %s", self.fase_sistema, nueva_fase)

        self.fase_sistema = nueva_fase
        self.coherencia_global = coherencia
        self.entropia_global = entropia
        self.drift_global = drift
        self.drawdown_actual = drawdown
        self.volatilidad_media = volatilidad
        self.er_global = er
        self.max_run_global = max_run

        # Actualizar drawdown máximo
        if drawdown > self.drawdown_maximo_historico:
            self.drawdown_maximo_historico = drawdown

        # Actualizar balance máximo
        if self.balance_total > self.balance_maximo:
            self.balance_maximo = self.balance_total

    def actualizar_balance(self, nuevo_balance):
        """Actualiza el balance y calcula drawdown."""
        self.balance_total = nuevo_balance
        if nuevo_balance > self.balance_maximo:
            self.balance_maximo = nuevo_balance
        if self.balance_maximo > 0:
            self.drawdown_actual = (self.balance_maximo - nuevo_balance) / self.balance_maximo
        else:
            self.drawdown_actual = 0.0

    def registrar_operacion(self, operacion_dict):
        """Registra una operación completada en las estadísticas."""
        self.ventana_operaciones.append(operacion_dict)
        self.contador_operaciones += 1

        resultado = operacion_dict.get("result_pct", 0)
        if resultado > 0:
            self.stats["aciertos"] += 1
            self.stats["tp_prom"].append(operacion_dict.get("tp_dyn", 0))
        else:
            self.stats["fallos"] += 1
            self.stats["sl_prom"].append(operacion_dict.get("sl_dyn", 0))

        self.stats["r_medio"].append(resultado)
        self.stats["energia_prom"].append(operacion_dict.get("energia_in", 0))
        self.stats["entropia_prom"].append(operacion_dict.get("entropia_in", 0))
        self.stats["cdr_prom"].append(operacion_dict.get("cdr_phi_in", 0))

    def obtener_win_rate(self, ultimas_n=20):
        """Calcula el win rate de las últimas N operaciones."""
        ops = list(self.ventana_operaciones)[-ultimas_n:]
        if not ops:
            return 0.9  # Valor por defecto
        wins = sum(1 for op in ops if op.get("result_pct", 0) > 0)
        return wins / len(ops)

    def agregar_posicion(self, posicion):
        """Agrega una posición abierta de forma thread-safe."""
        with self.posiciones_lock:
            self.posiciones_abiertas.append(posicion)

    def remover_posicion(self, symbol):
        """Remueve una posición cerrada de forma thread-safe."""
        with self.posiciones_lock:
            self.posiciones_abiertas = [
                p for p in self.posiciones_abiertas if p.symbol != symbol
            ]

    def obtener_posiciones_count(self):
        """Retorna el número de posiciones abiertas."""
        with self.posiciones_lock:
            return len(self.posiciones_abiertas)

    def verificar_drawdown_severo(self):
        """
        Verifica si el drawdown es severo (>25%) y activa restricciones.
        Parte VI, Sección 6.3.
        """
        if self.drawdown_actual > config.DRAWDOWN_SEVERO:
            if not self.drawdown_severo_activo:
                self.drawdown_severo_activo = True
                self.drawdown_severo_timestamp = datetime.utcnow()
                logging.warning("⚠ DRAWDOWN SEVERO activado: %.2f%%", self.drawdown_actual * 100)
        elif self.drawdown_severo_activo:
            if self.drawdown_actual < config.DRAWDOWN_RECUPERACION:
                if self.drawdown_severo_timestamp:
                    horas_transcurridas = (datetime.utcnow() - self.drawdown_severo_timestamp).total_seconds() / 3600
                    if horas_transcurridas >= config.DRAWDOWN_RECUPERACION_HORAS:
                        self.drawdown_severo_activo = False
                        self.drawdown_severo_timestamp = None
                        logging.info("✓ Drawdown severo desactivado tras recuperación")

    def verificar_modo_avion(self):
        """
        Verifica si se debe activar el modo avión.
        Parte XIX: si más de 3 reinicios en 10 minutos.
        """
        ahora = time.time()
        ventana = config.MODO_AVION_VENTANA_MINUTOS * 60
        reinicios_recientes = [t for t in self.reinicios_recientes if ahora - t < ventana]

        if len(reinicios_recientes) >= config.MODO_AVION_REINICIOS_UMBRAL:
            if not self.modo_avion:
                self.modo_avion = True
                self.modo_avion_timestamp = datetime.utcnow()
                logging.critical("🛫 MODO AVIÓN ACTIVADO - Inestabilidad detectada")

    def registrar_reinicio(self):
        """Registra un reinicio de módulo."""
        self.reinicios_recientes.append(time.time())
        self.verificar_modo_avion()
