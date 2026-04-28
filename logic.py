import numpy as np
from sklearn.linear_model import SGDClassifier


class MLStrategy:
    def __init__(self):
        # Online learning model (logistic regression via SGD)
        self.model = SGDClassifier(loss="log_loss")

        self.trained = False
        self.prices = []

    # -------------------------
    # DATA INGESTION
    # -------------------------
    def add_price(self, price: float):
        self.prices.append(float(price))

    # -------------------------
    # FEATURE ENGINEERING
    # -------------------------
    def _features(self):
        """
        Creates a simple but effective feature set:
        - momentum (last return)
        - previous momentum
        - trend (mean returns)
        - volatility (std returns)
        """

        if len(self.prices) < 6:
            return None

        p = np.array(self.prices)
        r = np.diff(p) / p[:-1]

        # safety check (prevents NaN crashes)
        if len(r) < 5:
            return None

        features = np.array([
            r[-1],                  # short-term momentum
            r[-2],                  # lag momentum
            np.mean(r[-5:]),        # trend strength
            np.std(r[-5:])          # volatility
        ]).reshape(1, -1)

        return features

    # -------------------------
    # PREDICTION (PROBABILITY)
    # -------------------------
    def predict(self):
        x = self._features()

        if x is None:
            return 0.5  # neutral default

        if not self.trained:
            return 0.5  # no model yet → neutral

        return self.model.predict_proba(x)[0][1]

    # -------------------------
    # TRAINING (ONLINE LEARNING)
    # -------------------------
    def update(self):
        x = self._features()

        if x is None:
            return

        # LABEL:
        # 1 = price went up, 0 = price went down
        y = 1 if self.prices[-1] > self.prices[-2] else 0

        if not self.trained:
            self.model.partial_fit(x, [y], classes=[0, 1])
            self.trained = True
        else:
            self.model.partial_fit(x, [y])

    # -------------------------
    # TRADING SIGNAL ENGINE
    # -------------------------
    def act(self):
        """
        Converts ML probability → trading signal
        """

        prob = self.predict()

        if prob > 0.55:
            return "BUY"
        elif prob < 0.45:
            return "SELL"
        else:
            return "HOLD"