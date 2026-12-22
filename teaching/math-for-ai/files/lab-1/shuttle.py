"""Helper code for Lab 1, Mathematics for Artificial Intelligence, UTEP, Spring 2027.

You do not need to change anything in this file. It has four things in it:

    NASA's data        mass_t, mass, t, altitude, speed, accel
    make_flights       makes simulated flights in which something has gone wrong
    Network            the small neural network we all start with
    check_...          the checks at the end of each part

It needs NumPy and nothing else.
"""

import numpy as np

# ---- NASA's data for STS-121 (Discovery, July 4, 2006) --------------------------------------
# From NASA's classroom activities on the shuttle ascent, published with Texas Instruments.

# Total mass in kilograms, every 10 seconds until the boosters separate.
mass_t = np.arange(0, 121, 10.0)
mass = np.array(
    [
        2051113,
        1935155,
        1799290,
        1681120,
        1567611,
        1475282,
        1376301,
        1277921,
        1177704,
        1075683,
        991872,
        913254,
        880377,
    ],
    dtype=float,
)

# Time (s), altitude (m), speed (m/s) and acceleration (m/s^2), every 20 seconds.
_table = np.array(
    [
        [0, -8, 0, 2.45],
        [20, 1244, 139, 18.62],
        [40, 5377, 298, 16.37],
        [60, 11617, 433, 19.40],
        [80, 19872, 685, 24.50],
        [100, 31412, 1026, 24.01],
        [120, 44726, 1279, 8.72],
        [140, 57396, 1373, 9.70],
        [160, 67893, 1490, 10.19],
        [180, 77485, 1634, 10.68],
        [200, 85662, 1800, 11.17],
        [220, 92481, 1986, 11.86],
        [240, 98004, 2191, 12.45],
        [260, 102301, 2417, 13.23],
        [280, 105321, 2651, 13.92],
        [300, 107449, 2915, 14.90],
        [320, 108619, 3203, 15.97],
        [340, 108942, 3516, 17.15],
        [360, 108543, 3860, 18.62],
        [380, 107690, 4216, 20.29],
        [400, 106539, 4630, 22.34],
        [420, 105142, 5092, 24.89],
        [440, 103775, 5612, 28.03],
        [460, 102807, 6184, 29.01],
        [480, 102552, 6760, 29.30],
        [500, 103297, 7327, 29.01],
        [520, 105069, 7581, 0.10],
    ]
)
t, altitude, speed, accel = _table.T


# ---- Simulated flights ----------------------------------------------------------------------
STEP = 0.2  # seconds between readings
READINGS = 60  # readings in one flight, so 12 seconds
BEFORE = 20  # readings before anything goes wrong, so 4 seconds


class Flights:
    """A set of simulated flights. Each row is one flight.

    time         (n, 60)     seconds after liftoff
    accel        (n, 60)     measured acceleration, m/s^2
    temperature  (n, 6, 60)  two temperature sensors on each of three engines (1 is normal)
    failing      (n,)        True if an engine is failing, False if its sensors have failed
    """

    def __init__(self, time, accel, temperature, failing):
        self.time, self.accel, self.temperature, self.failing = time, accel, temperature, failing

    def __len__(self):
        return len(self.failing)


def make_flights(n, seed):
    """Make n flights. In every one, both temperature sensors on one engine start to climb.

    In about half of them, that engine is failing and has lost 3% to 20% of its thrust.
    In the others, the engine is fine and its two sensors have failed.
    """
    rng = np.random.default_rng(seed)
    failing = rng.integers(0, 2, n).astype(bool)
    time = rng.uniform(140, 408, n)[:, None] + STEP * np.arange(READINGS)
    engine = rng.integers(0, 3, n)
    since = np.clip((np.arange(READINGS) - BEFORE) * STEP, 0, None)
    rise = 1 - np.exp(-since / rng.uniform(1, 4, n)[:, None])

    # Acceleration: NASA's data, a 1% difference from flight to flight, and the lost thrust.
    loss = rng.uniform(0.03, 0.20, n) * failing
    a = np.interp(time, t, accel) * (1 + 0.01 * rng.standard_normal(n))[:, None]
    a = a * (1 - loss[:, None] / 3 * rise)
    # The sway of the propellant in the tank, and the error of the instrument.
    sway = 0.5 * rng.uniform(0.5, 1.5, n)[:, None]
    frequency = rng.uniform(0.3, 0.6, n)[:, None]
    phase = rng.uniform(0, 2 * np.pi, n)[:, None]
    a = a + sway * np.sin(2 * np.pi * frequency * STEP * np.arange(READINGS) + phase)
    a = a + 0.3 * rng.standard_normal((n, READINGS))

    # Temperature: both sensors on one engine climb by 15% to 35%, whatever the reason.
    temp = 1 + 0.01 * rng.standard_normal((n, 6, READINGS))
    climb = rng.uniform(0.15, 0.35, n)[:, None] * rise
    for k in (0, 1):
        temp[np.arange(n), 2 * engine + k] += climb
    return Flights(time, a, temp, failing)


# ---- The neural network ---------------------------------------------------------------------
class Network:
    """An ordinary neural network with two hidden layers, of 64 and 32 units.

    We take it as given in Lab 1. By Class 12, you will be able to derive every line of fit().
    """

    def __init__(self, seed=0):
        self.seed = seed

    def fit(self, X, y, epochs=200, batch=100, rate=1e-3, shrink=1e-4, patience=15):
        rng = np.random.default_rng(self.seed)
        X, y = np.asarray(X, float), np.asarray(y, float)
        self.mean, self.std = X.mean(0), X.std(0) + 1e-9
        X = (X - self.mean) / self.std
        # We keep one flight in ten aside, and we stop when we no longer improve on them.
        order = rng.permutation(len(X))
        cut = len(X) // 10
        hold, train = order[:cut], order[cut:]
        size = [X.shape[1], 64, 32, 1]
        self.W = [rng.standard_normal((a, b)) * np.sqrt(2 / a) for a, b in zip(size, size[1:])]
        self.b = [np.zeros(b) for b in size[1:]]
        P = self.W + self.b
        m, v, step = [0 * p for p in P], [0 * p for p in P], 0
        best, kept, since = np.inf, None, 0
        for _ in range(epochs):
            rng.shuffle(train)
            for i in range(0, len(train), batch):
                j = train[i : i + batch]
                step += 1
                h = [X[j]]
                for W, b in zip(self.W[:-1], self.b[:-1]):
                    h.append(np.maximum(h[-1] @ W + b, 0))
                d = (_sigmoid(h[-1] @ self.W[-1] + self.b[-1])[:, 0] - y[j])[:, None] / len(j)
                gW, gb = [], []
                for k in (2, 1, 0):
                    gW.insert(0, h[k].T @ d + shrink * self.W[k])
                    gb.insert(0, d.sum(0))
                    if k:
                        d = (d @ self.W[k].T) * (h[k] > 0)
                for i_, (p, g) in enumerate(zip(P, gW + gb)):
                    m[i_] = 0.9 * m[i_] + 0.1 * g
                    v[i_] = 0.999 * v[i_] + 0.001 * g * g
                    size_now = np.sqrt(v[i_] / (1 - 0.999**step)) + 1e-8
                    p -= rate * m[i_] / (1 - 0.9**step) / size_now
            q = np.clip(self._forward(X[hold]), 1e-7, 1 - 1e-7)
            loss = -np.mean(y[hold] * np.log(q) + (1 - y[hold]) * np.log(1 - q))
            if loss < best - 1e-4:
                best, kept, since = loss, [p.copy() for p in P], 0
            else:
                since += 1
                if since >= patience:
                    break
        for p, k in zip(P, kept):
            p[...] = k
        return self

    def _forward(self, X):
        for W, b in zip(self.W[:-1], self.b[:-1]):
            X = np.maximum(X @ W + b, 0)
        return _sigmoid(X @ self.W[-1] + self.b[-1])[:, 0]

    def predict(self, X):
        """Our probability, from 0 to 1, that an engine is failing in each flight."""
        return self._forward((np.asarray(X, float) - self.mean) / self.std)


def _sigmoid(z):
    return 1 / (1 + np.exp(-np.clip(z, -40, 40)))


# ---- The chatbot ----------------------------------------------------------------------------
def llm_prompt(flights, examples=20, hint="", column=None, title=""):
    """Write a prompt for a chatbot. The first flights come with the right answer.

    hint     extra sentences that we add to the instructions
    column   one more number for every reading, with the same shape as flights.accel
    title    the name of that column
    """
    lines = [
        "Below are readings from simulated space shuttle flights. In every flight, both",
        "temperature sensors on one engine start to climb after about 4 seconds. In some",
        "flights, that engine is failing and has lost 3% to 20% of its thrust (answer E).",
        "In the others, the engine is fine and its two sensors have failed (answer S).",
        "Each flight has one row for each second, with the time after liftoff in seconds,",
        "the acceleration in m/s^2, and six temperatures, two for each engine (1.00 is normal).",
        f"The first {examples} flights come with the right answer. For flights {examples + 1} to {len(flights)},",
        "please answer E or S, one line for each flight, for example: 21 E",
        "Please do not write or run any code.",
    ]
    if title:
        lines.append(f"The last column is {title}.")
    if hint:
        lines.append(hint)

    def seconds(x):  # the average of the five readings in each second
        return x.reshape(*x.shape[:-1], -1, 5).mean(-1)

    a, temp, time = seconds(flights.accel), seconds(flights.temperature), seconds(flights.time)
    extra = None if column is None else seconds(np.asarray(column, float))
    for i in range(len(flights)):
        answer = f", answer {'E' if flights.failing[i] else 'S'}" if i < examples else ""
        lines.append(f"\nFlight {i + 1}{answer}")
        for k in range(a.shape[1]):
            row = [f"{time[i, k]:.1f}", f"{a[i, k]:.2f}"] + [f"{x:.2f}" for x in temp[i, :, k]]
            if extra is not None:
                row.append(f"{extra[i, k]:.4f}")
            lines.append(" ".join(row))
    return "\n".join(lines)


def read_answers(text, flights, examples=20):
    """Count how many of the chatbot's answers are right. Missing answers count as wrong."""
    import re

    found = {int(i): x.upper() for i, x in re.findall(r"(\d+)\W+([ESes])\b", text)}
    numbers = range(examples + 1, len(flights) + 1)
    if not any(i in found for i in numbers):
        print("Not yet. Paste the chatbot's answers between the quotation marks first.")
        return None
    missing = [i for i in numbers if i not in found]
    if missing:
        print(f"{len(missing)} answers are missing, and we count them as wrong.")
    right = [found.get(i) == ("E" if flights.failing[i - 1] else "S") for i in numbers]
    return np.array(right)


# ---- Checks ---------------------------------------------------------------------------------
def _filled(*values):
    if any(v is None or v is Ellipsis for v in values):
        print("Not yet. We still have a blank to fill in above.")
        return False
    return True


def check_fit(fit_line):
    """Try fit_line on points that lie exactly on y = 3x - 2, and on points that do not."""
    x = np.array([0.0, 1.0, 2.0, 5.0])
    out = fit_line(x, 3 * x - 2)
    if out is None or not _filled(*np.atleast_1d(np.array(out, dtype=object))):
        return
    slope, intercept = out
    if not (np.isclose(slope, 3) and np.isclose(intercept, -2)):
        print(
            f"Not yet. For points on y = 3x - 2, we should get 3 and -2, "
            f"and we got {slope:.3g} and {intercept:.3g}."
        )
        return
    y = np.array([1.0, 0.0, 4.0, 2.0])
    if not np.allclose(fit_line(x, y), np.polyfit(x, y, 1)):
        print("Not yet. We are right when the points lie on a line, and wrong when they do not.")
        return
    print("Good. Our fit_line works.")


def check_velocity(ve):
    if not _filled(ve):
        return
    if ve < 0:
        print(
            "Not yet. We got a negative speed, so we should look at the "
            "sign of the slope again."
        )
    elif ve < 1:
        print("Not yet. We may have the slope itself, or one over the answer.")
    elif 4300 < ve < 4700:
        print(f"Good. {ve:,.0f} m/s is close to the value in NASA's documents.")
    else:
        print(
            f"Not yet. We should be between 4,300 and 4,700 m/s, and we got "
            f"{ve:,.0f}. Did we use only 140 s to 420 s?"
        )


def check_prediction(predict_accel):
    p = predict_accel(np.array([200.0, 300.0, 400.0]))
    if not _filled(p):
        return
    got = accel[[10, 15, 20]]
    if np.shape(p) == (3,) and np.all(np.abs(p / got - 1) < 0.02):
        print("Good. We are within 2% of NASA's acceleration at 200, 300 and 400 seconds.")
    else:
        print(
            "Not yet. At 200, 300 and 400 seconds, we should be close " "to",
            got,
            "and we got",
            np.round(p, 2),
        )


def check_speed(ideal, added_up, gained):
    if not _filled(ideal, added_up, gained):
        return
    if not np.isclose(gained, 3719):
        print(
            "Not yet. For the speed the shuttle gained, we subtract the "
            "speed at 140 s from the speed at 420 s."
        )
    elif abs(ideal / added_up - 1) > 0.01:
        print(
            f"Not yet. The two ways should agree within 1%, and we got "
            f"{ideal:,.0f} and {added_up:,.0f} m/s."
        )
    else:
        print("Good. The two ways agree, and the shuttle gained less than either.")


def check_inputs(inputs, columns):
    f = make_flights(3, seed=0)
    try:
        X = inputs(f)
    except Exception as error:
        print(
            "Not yet. We still have a blank to fill in, or Python stopped " "with this message:",
            error,
        )
        return
    if not _filled(X):
        return
    if np.shape(X) != (3, columns):
        print(f"Not yet. We should have 3 rows and {columns} columns, and we got", np.shape(X))
        return
    last = np.asarray(X)[:, -READINGS:]
    if np.abs(last).max() > 0.5:
        print("Not yet. The last 60 columns should be small numbers around zero.")
    else:
        print("Good. Our inputs have the right shape and size.")
