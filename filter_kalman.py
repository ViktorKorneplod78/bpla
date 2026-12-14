def kalman(samples, initial, bias):
    """Состояние: угол в градусах и смещение гироскопа в градусах/с."""
    angle = initial
    p00, p01, p11 = 1.0, 0.0, 0.25
    for dt, rate, tilt in samples:
        angle += dt * (rate - bias)
        # Прогноз P для модели angle' = rate - bias, bias' = белый шум.
        a = p00 - 2 * dt * p01 + dt**2 * p11 + (0.4 * dt)**2
        b = p01 - dt * p11
        c = p11 + 0.03**2 * dt
        innovation = tilt - angle
        k0, k1 = a / (a + 1.0), b / (a + 1.0)
        angle += k0 * innovation
        bias += k1 * innovation
        p00, p01, p11 = (1 - k0) * a, (1 - k0) * b, c - k1 * b
        yield angle
