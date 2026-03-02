"""
SISTEMA CUÁNTICO-ALGORÍTMICO IGPA-Φ 280X - VERSIÓN 9.0
Configuración y Parámetros Globales (Parte XII, Sección 12.2)
"""

import logging
import os

# ===================================================================
# MODO DE EJECUCIÓN
# ===================================================================
LIVE_MODE = True
CAPITAL_INICIAL = 57.0  # USDT

# ===================================================================
# 20 ACTIVOS SELECCIONADOS (Parte II, Sección 2.1)
# Criterios: capitalización, liquidez, volatilidad, correlación diversificada
# ===================================================================
ACTIVOS = [
    "BTC/USDT", "ETH/USDT", "BNB/USDT", "SOL/USDT", "XRP/USDT",
    "ADA/USDT", "DOGE/USDT", "DOT/USDT", "LINK/USDT", "MATIC/USDT",
    "AVAX/USDT", "UNI/USDT", "ATOM/USDT", "LTC/USDT", "BCH/USDT",
    "ETC/USDT", "FIL/USDT", "APT/USDT", "OP/USDT", "ARB/USDT"
]

# Métricas de activos (datos representativos febrero 2026)
ACTIVOS_METRICAS = {
    "BTC/USDT":  {"cap_mm": 850000, "vol_diario_mm": 25000, "vol_tipica": 0.04, "corr_btc": 1.00, "factor_liquidez": 1.00},
    "ETH/USDT":  {"cap_mm": 350000, "vol_diario_mm": 15000, "vol_tipica": 0.05, "corr_btc": 0.85, "factor_liquidez": 0.95},
    "BNB/USDT":  {"cap_mm": 80000,  "vol_diario_mm": 3000,  "vol_tipica": 0.05, "corr_btc": 0.75, "factor_liquidez": 0.85},
    "SOL/USDT":  {"cap_mm": 60000,  "vol_diario_mm": 5000,  "vol_tipica": 0.08, "corr_btc": 0.70, "factor_liquidez": 0.80},
    "XRP/USDT":  {"cap_mm": 45000,  "vol_diario_mm": 4000,  "vol_tipica": 0.06, "corr_btc": 0.65, "factor_liquidez": 0.80},
    "ADA/USDT":  {"cap_mm": 25000,  "vol_diario_mm": 2000,  "vol_tipica": 0.07, "corr_btc": 0.70, "factor_liquidez": 0.75},
    "DOGE/USDT": {"cap_mm": 20000,  "vol_diario_mm": 3000,  "vol_tipica": 0.10, "corr_btc": 0.60, "factor_liquidez": 0.75},
    "DOT/USDT":  {"cap_mm": 12000,  "vol_diario_mm": 1500,  "vol_tipica": 0.07, "corr_btc": 0.72, "factor_liquidez": 0.70},
    "LINK/USDT": {"cap_mm": 15000,  "vol_diario_mm": 2000,  "vol_tipica": 0.08, "corr_btc": 0.68, "factor_liquidez": 0.72},
    "MATIC/USDT":{"cap_mm": 10000,  "vol_diario_mm": 1500,  "vol_tipica": 0.08, "corr_btc": 0.65, "factor_liquidez": 0.68},
    "AVAX/USDT": {"cap_mm": 12000,  "vol_diario_mm": 1800,  "vol_tipica": 0.09, "corr_btc": 0.67, "factor_liquidez": 0.70},
    "UNI/USDT":  {"cap_mm": 8000,   "vol_diario_mm": 1000,  "vol_tipica": 0.08, "corr_btc": 0.62, "factor_liquidez": 0.65},
    "ATOM/USDT": {"cap_mm": 8000,   "vol_diario_mm": 1200,  "vol_tipica": 0.08, "corr_btc": 0.60, "factor_liquidez": 0.65},
    "LTC/USDT":  {"cap_mm": 9000,   "vol_diario_mm": 1500,  "vol_tipica": 0.06, "corr_btc": 0.75, "factor_liquidez": 0.70},
    "BCH/USDT":  {"cap_mm": 8000,   "vol_diario_mm": 1200,  "vol_tipica": 0.07, "corr_btc": 0.72, "factor_liquidez": 0.68},
    "ETC/USDT":  {"cap_mm": 6000,   "vol_diario_mm": 1000,  "vol_tipica": 0.08, "corr_btc": 0.70, "factor_liquidez": 0.62},
    "FIL/USDT":  {"cap_mm": 5000,   "vol_diario_mm": 800,   "vol_tipica": 0.10, "corr_btc": 0.55, "factor_liquidez": 0.58},
    "APT/USDT":  {"cap_mm": 4000,   "vol_diario_mm": 700,   "vol_tipica": 0.12, "corr_btc": 0.50, "factor_liquidez": 0.55},
    "OP/USDT":   {"cap_mm": 3500,   "vol_diario_mm": 600,   "vol_tipica": 0.12, "corr_btc": 0.48, "factor_liquidez": 0.52},
    "ARB/USDT":  {"cap_mm": 3000,   "vol_diario_mm": 500,   "vol_tipica": 0.13, "corr_btc": 0.45, "factor_liquidez": 0.50},
}

# ===================================================================
# LÍMITES OPERATIVOS (Parte I, II)
# ===================================================================
MAX_CONCURRENT = 5  # Máximo 5 posiciones simultáneas
MAX_LEVERAGE = 100
MIN_CDR_PHI = 3.0

# Apalancamiento máximo por régimen (Parte II, Sección 2.2)
LEVERAGE_MAX = {
    "caos": 1,
    "hipervolatilidad": 25,
    "lateral_severo": 15,
    "lateral_suave": 30,
    "normal": 70,
    "favorable": 85,
    "optimo": 100
}

# CDR-Φ mínimo por régimen
CDR_PHI_MIN = {
    "caos": 0,
    "hipervolatilidad": 3.5,
    "lateral_severo": 2.5,
    "lateral_suave": 2.8,
    "normal": 3.0,
    "favorable": 3.2,
    "optimo": 3.5
}

# Operaciones por activo por régimen (Parte II, Sección 2.2)
OPS_POR_ACTIVO = {
    "caos": 0,
    "hipervolatilidad": 3,
    "lateral_severo": 3,
    "lateral_suave": 5,
    "normal": 7,
    "favorable": 10,
    "optimo": 14
}

# Precisión esperada por régimen
PRECISION_ESPERADA = {
    "caos": 0.0,
    "hipervolatilidad": 0.88,
    "lateral_severo": 0.85,
    "lateral_suave": 0.88,
    "normal": 0.90,
    "favorable": 0.93,
    "optimo": 0.95
}

# ===================================================================
# APRENDIZAJE Y CHECKPOINTS (Parte VII, VIII)
# ===================================================================
FREEZE_INTERVAL_DAYS = 7
FREEZE_DURATION_HOURS = 6
CHECKPOINT_INTERVAL_HOURS = 24
ROLLBACK_WINRATE_THRESHOLD = 0.80
ROLLBACK_DRAWDOWN_THRESHOLD = 0.20
MODELO_BASE_RECALIBRACION_DIAS = 30
MODELO_BASE_VENTANA_MESES = 12
ENFRIAMIENTO_CADA_OPS = 1000
ENFRIAMIENTO_DURACION_HORAS = 2
QONN_META_APRENDIZAJE_CADA = 50
QONN_VALIDACION_SPLIT = 0.20
QONN_SOBREAJUSTE_UMBRAL = 0.05
PESOS_ONLINE_RATIO = 0.85
PESOS_BASE_RATIO = 0.15

# ===================================================================
# RIESGO SISTÉMICO (Parte III, Sección 3.10)
# ===================================================================
SRF_EXPOSURE_THRESHOLDS = [0.4, 0.7, 0.85]
SRF_EXPOSURE_FACTORS = [1.0, 0.6, 0.3, 0.0]  # normal, reducida, mínima, cuarentena

# ===================================================================
# GESTIÓN DE ÓRDENES (Parte V, Sección 5.6)
# ===================================================================
MAX_ORDERS_PENDING = 10
ORDER_TIMEOUT_SEC = 5
RATE_LIMIT_PER_MINUTE = 1200
PROFUNDIDAD_LIMITE_PCT = 0.05  # 5% de profundidad en primeros 5 niveles

# ===================================================================
# COSTES OPERATIVOS (Parte IV)
# ===================================================================
COMISION_TAKER = 0.0004  # 0.04% por lado
COMISION_MAKER = 0.0002  # 0.02% por lado
FUNDING_RATE_HORA = 0.00001  # 0.001% por hora
COSTE_FIJO_APERTURA_CIERRE = 0.0006  # 0.06% total (apertura + cierre)
VALOR_ESPERADO_MINIMO_FACTOR = 3  # E[R] > 3 × C_tot

# ===================================================================
# SLIPPAGE (Parte IV, Sección 4.2)
# ===================================================================
SLIPPAGE_ALPHA_INICIAL = 0.1
SLIPPAGE_BETA_INICIAL = 0.05
SLIPPAGE_GAMMA_INICIAL = 0.2
SLIPPAGE_MAX = 0.01  # Cota superior del 1%
SLIPPAGE_RECALIBRACION_SEMANAL = True

# ===================================================================
# ENERGÍA Y ENTROPÍA (Parte III, Secciones 3.3, 3.4)
# ===================================================================
ENERGIA_DERIVADAS_ORDEN = 5  # Hasta crackle (5° derivada)
ENTROPIA_RENYI_Q_COLAS = 0.5
ENTROPIA_RENYI_Q_DIVERSIFICACION = 2.0
ENTROPIA_MAX = 0.5  # H_max empírico

# ===================================================================
# FILTRO DE KALMAN-BUCY (Parte III, Sección 3.7)
# ===================================================================
KALMAN_R = 0.02  # Varianza de observación
KALMAN_Q = 0.01  # Varianza del proceso
KALMAN_TH_INICIAL = 0.85  # Umbral inicial

# ===================================================================
# NORMALIZACIÓN CUÁNTICA (Parte III, Sección 3.1.1)
# ===================================================================
NORMALIZACION_DELTA = 0.05  # Factor de amplitud sinusoidal
NORMALIZACION_VENTANA_EMA = 100  # Períodos para media móvil exponencial

# ===================================================================
# DERIVADA FRACCIONAL (Parte III, Sección 3.1.2)
# ===================================================================
DERIVADA_FRACCIONAL_KAPPA = 0.1
DERIVADA_FRACCIONAL_ALPHA_MIN = 0.4
DERIVADA_FRACCIONAL_ALPHA_MAX = 0.8

# ===================================================================
# SCORE DINÁMICO (Parte III, Sección 3.2)
# ===================================================================
SCORE_FASE_UMBRAL_REAJUSTE = 15.0  # grados
SCORE_LAMBDA_ACOPLAMIENTO = 0.2

# ===================================================================
# CDR-Φ (Parte III, Sección 3.5)
# ===================================================================
CDR_PHI_PESO_REG_MIN = 0.7
CDR_PHI_PESO_REG_MAX = 1.3
CDR_PHI_ER_REF = 0.3

# ===================================================================
# EFFICIENCY RATIO (Parte III, Sección 3.6)
# ===================================================================
ER_PERIODOS = 20
ER_LATERALIDAD_UMBRAL = 0.15
RUNS_VENTANA = 100
RUNS_LATERALIDAD_UMBRAL = 3

# ===================================================================
# CONFIANZA GLOBAL (Parte III, Sección 3.8)
# ===================================================================
CONFIANZA_LAMBDA = 0.2
CONFIANZA_MU = 0.1

# ===================================================================
# DRAWDOWN (Parte VI, Sección 6.3)
# ===================================================================
DRAWDOWN_SEVERO = 0.25
DRAWDOWN_RECUPERACION = 0.15
DRAWDOWN_RECUPERACION_HORAS = 48
DRAWDOWN_MAX_PERMITIDO = 0.35

# ===================================================================
# ESCENARIOS EXTREMOS (Parte II, Sección 2.5)
# ===================================================================
HIPERVOLATILIDAD_LEVERAGE_MAX = 25
HIPERVOLATILIDAD_CDR_MIN = 3.5
TRAILING_STOP_AGRESIVO = 0.01  # 1% retroceso
CUARENTENA_ENERGIA_MIN = 0.65
CUARENTENA_ENTROPIA_MAX = 0.35
CUARENTENA_DURACION_MIN = 15  # minutos
FLASH_CRASH_VOLUMEN_FACTOR = 10
FLASH_CRASH_COBERTURA_PCT = 0.20
SPREAD_ANOMALO_FACTOR = 5

# ===================================================================
# EVENTOS MACRO (Parte II, Sección 2.5)
# ===================================================================
EVENTO_MACRO_T_MENOS_30 = 30 * 60  # 30 minutos en segundos
EVENTO_MACRO_T_MENOS_15 = 15 * 60  # 15 minutos en segundos
EVENTO_MACRO_T_PLUS_15 = 15 * 60   # 15 minutos post-evento

# ===================================================================
# TRANSICIÓN SUAVE ENTRE REGÍMENES (Parte II, Sección 2.2)
# ===================================================================
REGIMEN_SUAVIZADO_TAU = 30 * 60  # 30 minutos en segundos

# ===================================================================
# MONITOR DE SALUD DEL EDGE (Parte I)
# ===================================================================
SHARPE_VENTANA_DIAS = 30
SHARPE_MINIMO = 0.5
SHARPE_DIAS_CONSECUTIVOS = 7
PROFIT_FACTOR_VENTANA_OPS = 100
PROFIT_FACTOR_MINIMO = 1.2
PROFIT_FACTOR_DIAS = 10
CORRELACION_IGPA_RESULTADO_MINIMA = 0.2
CORRELACION_DIAS = 15
REJUVENECIMIENTO_SIMULACION_HORAS = 48
REJUVENECIMIENTO_MODELO_MESES_ATRAS = 3

# ===================================================================
# SISTEMA SPOT (Parte XV)
# ===================================================================
SPOT_UTILIDAD_TRANSFERENCIA_PCT = 0.30  # 30% de utilidades
SPOT_BALANCE_MINIMO_OPERACION = 100.0  # USDT mínimo para operar
SPOT_MAX_POSICIONES = 5
SPOT_MAX_OPS_DIA = 20
SPOT_SL_FIJO = 0.02  # 2%
SPOT_CDR_MIN = 2.8
SPOT_IGPA_MIN = 0.7
SPOT_PROB_TP_MIN = 0.80
SPOT_RENTABILIDAD_EXTRAORDINARIA = 0.10  # 10%
SPOT_CERTEZA_EXTRAORDINARIA = 0.90
SPOT_ACTIVO_EXTERNO_RENTABILIDAD_MIN = 0.10
SPOT_ACTIVO_EXTERNO_CERTEZA_MIN = 0.90
SPOT_ACTIVO_EXTERNO_SLIPPAGE_MAX = 0.005
SPOT_ACTIVO_EXTERNO_CORR_BTC_MAX = 0.9
SPOT_ACTIVO_EXTERNO_CAPITAL_MAX_PCT = 0.30

# ===================================================================
# COMUNICACIONES HF-SPOT (Parte XXI)
# ===================================================================
HEARTBEAT_INTERVALO = 5  # segundos
HEARTBEAT_TIMEOUT = 30  # segundos
BUFFER_MENSAJES_MAX = 1000
COMUNICACION_TEST_INTERVALO_HORAS = 24
COMUNICACION_LATENCIA_MAX = 5.0  # segundos

# ===================================================================
# MULTI-EXCHANGE (Parte XVI)
# ===================================================================
EXCHANGE_FALLBACK_TIMEOUT = 10  # segundos
EXCHANGE_MAX_CAPITAL_PCT = 0.50  # 50% máximo por exchange
EXCHANGE_REBALANCEO_SEMANAL = True

# ===================================================================
# PROTOCOLO DE PÁNICO (Parte XVIII)
# ===================================================================
PANICO_VOLUMEN_EXTREMO_FACTOR = 10
PANICO_ORDENES_EJECUCIONES_RATIO = 0.5
PANICO_NEWS_SCORE_UMBRAL = 0.8
PANICO_PRECAUCION_LEVERAGE_FACTOR = 0.5
PANICO_LOCKDOWN_LEVERAGE = 5

# ===================================================================
# MODO AVIÓN (Parte XIX)
# ===================================================================
MODO_AVION_REINICIOS_UMBRAL = 3
MODO_AVION_VENTANA_MINUTOS = 10
MODO_AVION_LEVERAGE = 5

# ===================================================================
# LIQUIDEZ EJECUTABLE (Parte XX)
# ===================================================================
LIQUIDEZ_VOLUMEN_EJECUTADO_PCT = 0.20  # 20% del volumen real reciente
LIQUIDEZ_CRISIS_PROFUNDIDAD_FACTOR = 0.10
LIQUIDEZ_CRISIS_SPREAD_FACTOR = 10

# ===================================================================
# PLANIFICACIÓN TÁCTICA DIARIA (Parte XXII)
# ===================================================================
DAILY_PLANNER_BACKTEST_DIAS = 30
DAILY_PLANNER_MONTE_CARLO_TRAYECTORIAS = 1000
DAILY_PLANNER_MEJORA_MINIMA_SHARPE = 0.05
DAILY_PLANNER_SUAVIZADO_ANTERIOR = 0.70
DAILY_PLANNER_SUAVIZADO_NUEVO = 0.30
DAILY_PLANNER_TIEMPO_LIMITE_MINUTOS = 30

# ===================================================================
# MEMORIA MULTIANUAL (Parte XVII)
# ===================================================================
MEMORIA_ULTRA_LARGO_ANOS = 5
MEMORIA_RECALIBRACION_MESES = 6
MEMORIA_DESVIACION_MAX = 0.20  # 20% máximo respecto al ancla
REGIMEN_NO_VISTO_LEVERAGE_FACTOR = 0.30
REGIMEN_NO_VISTO_CHECKPOINT_HORAS = 6

# ===================================================================
# CIBERSEGURIDAD (Parte IX)
# ===================================================================
CIBER_REPLICAS_POR_CAPA = 3
CIBER_RATE_LIMIT_POR_IP = 100  # peticiones por segundo
CIBER_HONEYPOT_REGENERACION_MS = 1000
CIBER_CHECKSUM_INTERVALO_MS = 100

# ===================================================================
# LOGGING
# ===================================================================
LOG_LEVEL = logging.INFO
LOG_FORMAT = '%(asctime)s.%(msecs)03d [%(levelname)s] %(message)s'
LOG_DATEFMT = '%Y-%m-%d %H:%M:%S'

logging.basicConfig(
    level=LOG_LEVEL,
    format=LOG_FORMAT,
    datefmt=LOG_DATEFMT
)

# ===================================================================
# API KEYS (desde variables de entorno)
# ===================================================================
BINANCE_API_KEY = os.environ.get('BINANCE_API_KEY', '')
BINANCE_SECRET = os.environ.get('BINANCE_SECRET', '')
BYBIT_API_KEY = os.environ.get('BYBIT_API_KEY', '')
BYBIT_SECRET = os.environ.get('BYBIT_SECRET', '')
OKX_API_KEY = os.environ.get('OKX_API_KEY', '')
OKX_SECRET = os.environ.get('OKX_SECRET', '')
OKX_PASSPHRASE = os.environ.get('OKX_PASSPHRASE', '')
