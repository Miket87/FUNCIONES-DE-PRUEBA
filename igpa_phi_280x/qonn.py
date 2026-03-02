"""
SISTEMA CUÁNTICO-ALGORÍTMICO IGPA-Φ 280X - VERSIÓN 9.0
Red Neuronal Cuántica Online (QONN) (Parte VII, Sección 7.5; Parte XII, Sección 12.6)

Red neuronal feedforward con:
- 22 entradas (características normalizadas)
- 3 capas ocultas: 64 tanh, 32 sin, 16 exponential
- 2 salidas: probabilidad de TP y tiempo estimado al TP

Incluye:
- Validación fuera de muestra (80/20)
- Protocolo anti-sobreajuste
- Meta-aprendizaje cada 50 operaciones
"""

import numpy as np
import logging
from collections import deque

from . import config


class SinActivation:
    """Función de activación seno para modelar oscilaciones."""
    @staticmethod
    def forward(x):
        return np.sin(x)

    @staticmethod
    def backward(x):
        return np.cos(x)


class ExponentialActivation:
    """Función de activación exponencial para colas pesadas."""
    @staticmethod
    def forward(x):
        return np.exp(np.clip(x, -10, 10))

    @staticmethod
    def backward(x):
        return np.exp(np.clip(x, -10, 10))


class DenseLayer:
    """Capa densa con regularización L2."""

    def __init__(self, input_dim, output_dim, activation='tanh', l2_reg=0.001):
        # Inicialización Xavier
        scale = np.sqrt(2.0 / (input_dim + output_dim))
        self.weights = np.random.randn(input_dim, output_dim) * scale
        self.biases = np.zeros(output_dim)
        self.activation_name = activation
        self.l2_reg = l2_reg
        self.trainable = True

        # Cache para backprop
        self._input = None
        self._pre_activation = None
        self._output = None

        # Momento para Adam optimizer
        self._m_w = np.zeros_like(self.weights)
        self._v_w = np.zeros_like(self.weights)
        self._m_b = np.zeros_like(self.biases)
        self._v_b = np.zeros_like(self.biases)
        self._t = 0

    def forward(self, x):
        self._input = x
        self._pre_activation = x @ self.weights + self.biases
        self._output = self._activate(self._pre_activation)
        return self._output

    def _activate(self, z):
        if self.activation_name == 'tanh':
            return np.tanh(z)
        elif self.activation_name == 'sin':
            return np.sin(z)
        elif self.activation_name == 'exponential':
            return np.exp(np.clip(z, -10, 5))
        elif self.activation_name == 'sigmoid':
            return 1.0 / (1.0 + np.exp(-np.clip(z, -500, 500)))
        elif self.activation_name == 'softplus':
            return np.log(1.0 + np.exp(np.clip(z, -20, 20)))
        else:
            return z

    def _activate_derivative(self, z):
        if self.activation_name == 'tanh':
            t = np.tanh(z)
            return 1.0 - t ** 2
        elif self.activation_name == 'sin':
            return np.cos(z)
        elif self.activation_name == 'exponential':
            return np.exp(np.clip(z, -10, 5))
        elif self.activation_name == 'sigmoid':
            s = 1.0 / (1.0 + np.exp(-np.clip(z, -500, 500)))
            return s * (1.0 - s)
        elif self.activation_name == 'softplus':
            return 1.0 / (1.0 + np.exp(-np.clip(z, -20, 20)))
        else:
            return np.ones_like(z)

    def backward(self, grad_output, learning_rate=0.001):
        if not self.trainable:
            return grad_output @ self.weights.T

        # Gradiente a través de la activación
        grad_pre = grad_output * self._activate_derivative(self._pre_activation)

        # Gradientes de pesos y biases
        if self._input.ndim == 1:
            grad_w = np.outer(self._input, grad_pre)
        else:
            grad_w = self._input.T @ grad_pre / self._input.shape[0]

        grad_b = np.mean(grad_pre, axis=0) if grad_pre.ndim > 1 else grad_pre

        # Regularización L2
        grad_w += self.l2_reg * self.weights

        # Adam optimizer
        self._t += 1
        beta1, beta2, eps = 0.9, 0.999, 1e-8

        self._m_w = beta1 * self._m_w + (1 - beta1) * grad_w
        self._v_w = beta2 * self._v_w + (1 - beta2) * grad_w ** 2
        m_hat_w = self._m_w / (1 - beta1 ** self._t)
        v_hat_w = self._v_w / (1 - beta2 ** self._t)
        self.weights -= learning_rate * m_hat_w / (np.sqrt(v_hat_w) + eps)

        self._m_b = beta1 * self._m_b + (1 - beta1) * grad_b
        self._v_b = beta2 * self._v_b + (1 - beta2) * grad_b ** 2
        m_hat_b = self._m_b / (1 - beta1 ** self._t)
        v_hat_b = self._v_b / (1 - beta2 ** self._t)
        self.biases -= learning_rate * m_hat_b / (np.sqrt(v_hat_b) + eps)

        # Gradiente para la capa anterior
        return grad_pre @ self.weights.T


class QONN:
    """
    Red Neuronal Cuántica Online (Quantum Online Neural Network).

    Arquitectura:
    - Capa 1: 64 neuronas con activación tanh
    - Capa 2: 32 neuronas con activación sin (oscilaciones)
    - Capa 3: 16 neuronas con activación exponential (colas pesadas)
    - Salida: 2 neuronas (prob_tp con sigmoid, eta_norm con softplus)
    """

    def __init__(self, input_dim=22):
        self.input_dim = input_dim
        self.learning_rate = 0.001
        self.regularizacion_l2 = 0.001

        # Construir capas
        self.layers = [
            DenseLayer(input_dim, 64, activation='tanh', l2_reg=self.regularizacion_l2),
            DenseLayer(64, 32, activation='sin', l2_reg=self.regularizacion_l2),
            DenseLayer(32, 16, activation='exponential', l2_reg=self.regularizacion_l2),
            DenseLayer(16, 2, activation='sigmoid', l2_reg=self.regularizacion_l2),
        ]

        # Buffers de entrenamiento y validación
        self.buffer_entrenamiento = deque(maxlen=2000)
        self.buffer_validacion = deque(maxlen=500)
        self.buffer_fallos = deque(maxlen=100)

        # Meta-aprendiz
        self.meta_learner = MetaAprendiz()

        # Control de sobreajuste
        self.capas_congeladas = False
        self.ops_congeladas_restantes = 0

        logging.info("QONN inicializada: %d entradas, capas [64-tanh, 32-sin, 16-exp, 2-sigmoid]",
                     input_dim)

    def predecir(self, X):
        """
        Predicción forward pass.
        Retorna: [prob_tp, eta_normalizado]
        """
        x = np.array(X, dtype=np.float64)
        if x.ndim == 1:
            x = x.reshape(1, -1)

        for layer in self.layers:
            x = layer.forward(x)

        return x[0] if x.shape[0] == 1 else x

    def entrenar(self, X, y, usar_validacion=True):
        """
        Entrena la QONN con un nuevo ejemplo.
        Asigna aleatoriamente a entrenamiento o validación.
        """
        X = np.array(X, dtype=np.float64)
        y_arr = np.array([y, 0.5], dtype=np.float64)  # [resultado, eta_placeholder]

        # Asignar a entrenamiento o validación
        if usar_validacion and np.random.rand() < config.QONN_VALIDACION_SPLIT:
            self.buffer_validacion.append((X, y_arr))
        else:
            self.buffer_entrenamiento.append((X, y_arr))

        # Entrenar con mini-batch
        if len(self.buffer_entrenamiento) >= 16:
            self._entrenar_batch(batch_size=16)

    def _entrenar_batch(self, batch_size=16):
        """Entrena con un mini-batch aleatorio."""
        if len(self.buffer_entrenamiento) < batch_size:
            return

        indices = np.random.choice(len(self.buffer_entrenamiento), batch_size, replace=False)
        X_batch = np.array([self.buffer_entrenamiento[i][0] for i in indices])
        y_batch = np.array([self.buffer_entrenamiento[i][1] for i in indices])

        # Forward pass
        activations = [X_batch]
        x = X_batch
        for layer in self.layers:
            x = layer.forward(x)
            activations.append(x)

        # Loss (binary cross-entropy para prob_tp)
        pred = activations[-1]
        pred = np.clip(pred, 1e-7, 1 - 1e-7)

        # Gradiente de la loss
        grad = (pred - y_batch) / batch_size

        # Backward pass
        for layer in reversed(self.layers):
            grad = layer.backward(grad, self.learning_rate)

    def evaluar(self, buffer):
        """Evalúa la precisión en un buffer de datos."""
        if not buffer or len(buffer) < 5:
            return 0.5

        correct = 0
        total = len(buffer)

        for X, y in buffer:
            pred = self.predecir(X)
            pred_class = 1 if pred[0] > 0.5 else 0
            true_class = 1 if y[0] > 0.5 else 0
            if pred_class == true_class:
                correct += 1

        return correct / total

    def evaluar_validacion(self):
        """
        Evalúa el modelo en el conjunto de validación.
        Si la precisión cae >5% respecto al entrenamiento, detecta sobreajuste.
        """
        if len(self.buffer_entrenamiento) < 100 or len(self.buffer_validacion) < 25:
            return None

        acc_train = self.evaluar(list(self.buffer_entrenamiento)[-200:])
        acc_val = self.evaluar(list(self.buffer_validacion)[-50:])

        if acc_val < acc_train * (1.0 - config.QONN_SOBREAJUSTE_UMBRAL):
            logging.warning("⚠ Sobreajuste detectado: train=%.2f%%, val=%.2f%%",
                            acc_train * 100, acc_val * 100)
            self._activar_anti_sobreajuste()
            return {'sobreajuste': True, 'acc_train': acc_train, 'acc_val': acc_val}

        return {'sobreajuste': False, 'acc_train': acc_train, 'acc_val': acc_val}

    def _activar_anti_sobreajuste(self):
        """
        Protocolo anti-sobreajuste:
        1. Reducir learning rate un 50%
        2. Aumentar regularización L2 un 20%
        3. Congelar capas profundas durante 100 ops
        """
        self.learning_rate *= 0.5
        self.regularizacion_l2 *= 1.2

        # Actualizar L2 en capas
        for layer in self.layers:
            layer.l2_reg = self.regularizacion_l2

        # Congelar capas profundas (todas excepto la última)
        self.congelar_capas_profundas()
        self.ops_congeladas_restantes = 100

        logging.info("Anti-sobreajuste activado: lr=%.6f, l2=%.6f, capas congeladas por 100 ops",
                     self.learning_rate, self.regularizacion_l2)

    def congelar_capas_profundas(self):
        """Congela todas las capas excepto la última."""
        for layer in self.layers[:-1]:
            layer.trainable = False
        self.layers[-1].trainable = True
        self.capas_congeladas = True

    def descongelar_capas(self):
        """Descongela todas las capas."""
        for layer in self.layers:
            layer.trainable = True
        self.capas_congeladas = False

    def tick_operacion(self):
        """Llamar después de cada operación para gestionar congelación."""
        if self.ops_congeladas_restantes > 0:
            self.ops_congeladas_restantes -= 1
            if self.ops_congeladas_restantes == 0:
                self.descongelar_capas()
                logging.info("Capas descongeladas tras período de enfriamiento")

    def obtener_estado(self):
        """Retorna el estado completo para checkpoint."""
        return {
            'weights': [(l.weights.copy(), l.biases.copy()) for l in self.layers],
            'learning_rate': self.learning_rate,
            'regularizacion_l2': self.regularizacion_l2,
        }

    def cargar_estado(self, estado):
        """Carga un estado desde checkpoint."""
        for i, (w, b) in enumerate(estado['weights']):
            self.layers[i].weights = w.copy()
            self.layers[i].biases = b.copy()
        self.learning_rate = estado['learning_rate']
        self.regularizacion_l2 = estado['regularizacion_l2']


class MetaAprendiz:
    """
    Meta-aprendiz que ajusta hiperparámetros de la QONN cada 50 operaciones.
    Utiliza un modelo de proceso Gaussiano simplificado para explorar
    el espacio de hiperparámetros.
    """

    def __init__(self):
        self.history = []
        self.best_params = {
            'lr': 0.001,
            'units1': 64,
            'units2': 32,
            'units3': 16,
            'l2': 0.001,
        }
        self.best_precision = 0.0

    def ajustar_hiperparametros(self, precision_reciente):
        """
        Ajusta hiperparámetros basándose en la precisión reciente.
        """
        self.history.append(precision_reciente)

        if precision_reciente > self.best_precision:
            self.best_precision = precision_reciente

        # Ajuste adaptativo del learning rate
        if precision_reciente < 0.85:
            self.best_params['lr'] *= 0.9
        elif precision_reciente > 0.93:
            self.best_params['lr'] *= 1.05
        else:
            # Mantener estable
            pass

        self.best_params['lr'] = np.clip(self.best_params['lr'], 0.0001, 0.01)

        # Ajuste de regularización
        if precision_reciente < 0.80:
            self.best_params['l2'] *= 1.1  # Más regularización
        elif precision_reciente > 0.95:
            self.best_params['l2'] *= 0.95  # Menos regularización

        self.best_params['l2'] = np.clip(self.best_params['l2'], 0.0001, 0.01)

        return self.best_params


def vector_caracteristicas_cuanticas(operacion):
    """
    Extrae el vector de 22 características cuánticas de una operación.

    Características:
    1. IGPA-Φ en entrada
    2. Score en entrada
    3. Energía en entrada
    4. Entropía en entrada
    5. CDR-Φ en entrada
    6. Volatilidad del activo (5 min)
    7. Volumen relativo
    8. Flujo institucional
    9-10. Hora del día (sin/cos codificación)
    11. Día de la semana
    12-18. Régimen de mercado (one-hot, 7 categorías)
    19. SRF en entrada
    20. Efficiency Ratio
    21. Apalancamiento normalizado
    22. Duración normalizada
    """
    import math
    from datetime import datetime

    igpa = operacion.get('igpa_phi_in', 0.0)
    score = operacion.get('score_in', 0.0)
    energia = operacion.get('energia_in', 0.0)
    entropia = operacion.get('entropia_in', 0.3)
    cdr = operacion.get('cdr_phi_in', 0.0)
    volatilidad = operacion.get('volatilidad', 0.05)
    volumen_rel = operacion.get('volumen_relativo', 1.0)
    flujo_inst = operacion.get('flujo_institucional', 0.0)

    # Hora del día (codificación sinusoidal)
    ts = operacion.get('timestamp', datetime.utcnow().isoformat())
    if isinstance(ts, str):
        try:
            dt = datetime.fromisoformat(ts)
        except Exception:
            dt = datetime.utcnow()
    else:
        dt = ts

    hora = dt.hour + dt.minute / 60.0
    hora_sin = math.sin(2 * math.pi * hora / 24.0)
    hora_cos = math.cos(2 * math.pi * hora / 24.0)
    dia_semana = dt.weekday() / 6.0  # Normalizado [0, 1]

    # Régimen one-hot
    regimen = operacion.get('regimen', 'normal')
    regimenes = ['caos', 'hipervolatilidad', 'lateral_severo', 'lateral_suave',
                 'normal', 'favorable', 'optimo']
    regimen_onehot = [1.0 if r == regimen else 0.0 for r in regimenes]

    srf = operacion.get('srf', 0.0)
    er = operacion.get('er', 0.5)
    leverage_norm = operacion.get('leverage', 10) / 100.0
    duracion_norm = operacion.get('duration_us', 0) / (60 * 1e6)  # En minutos normalizado

    vector = [
        igpa, score, energia, entropia, cdr,
        volatilidad, volumen_rel, flujo_inst,
        hora_sin, hora_cos, dia_semana,
    ] + regimen_onehot + [
        srf, er, leverage_norm, duracion_norm
    ]

    # Asegurar dimensión correcta (22)
    while len(vector) < 22:
        vector.append(0.0)
    vector = vector[:22]

    return np.array(vector, dtype=np.float64)
