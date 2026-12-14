from math import exp


def complementary(samples, initial, bias, tau=1.0):
    """Оценка угла в градусах. samples содержит тройки (шаг времени, скорость, угол акселерометра)."""
    angle = initial
    for dt, rate, tilt in samples:
        alpha = exp(-dt / tau)
        angle = alpha * (angle + dt * (rate - bias)) + (1 - alpha) * tilt
        yield angle
