import csv
from math import atan2, degrees, sqrt
from pathlib import Path
from statistics import mean

from filter_complementary import complementary
from filter_kalman import kalman

def main():
    with Path(__file__).with_name("input.csv").open(newline="") as source:
        rows = list(csv.DictReader(source))
    times = [float(r["time_s"]) for r in rows]
    rates = [degrees(float(r["gyro_z_rad_s"])) for r in rows]
    tilts = [degrees(atan2(-float(r["acc_y_m_s2"]), float(r["acc_x_m_s2"]))) for r in rows]
    start = next(i for i, t in enumerate(times) if t >= 1)
    initial = mean(tilts[:start])
    bias = mean(rates[:start])
    motion = [(times[i] - times[i-1], rates[i], tilts[i]) for i in range(start, len(rows))]
    ref = [float(r["angle_ref_deg"]) for r in rows[start:]]
    comp = list(complementary(motion, initial, bias))
    kal = list(kalman(motion, initial, bias))
    print(f'{"Углы, градусы":24} {"RMSE":>7} {"max |Δ|":>8}')
    for label, values, target in [
        ("Акселерометр", tilts[start:], ref),
        ("Компл. без калибровки", complementary(motion, initial, 0), ref),
        ("Компл. с калибровкой", comp, ref),
        ("Калман", kal, ref),
        ("Компл. минус Калман", comp, kal),
    ]:
        errors = [x - y for x, y in zip(values, target, strict=True)]
        print(f'{label:24} {sqrt(mean(e*e for e in errors)):7.3f} {max(map(abs, errors)):8.3f}')


if __name__ == "__main__":
    main()
