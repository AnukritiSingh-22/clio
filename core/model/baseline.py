class BaselineModel:
    def __init__(self, alpha=0.2):
        self.alpha = alpha
        self.mean = {}
        self.var = {}

    def update(self, features):
        for k, v in features.items():
            if k not in self.mean:
                self.mean[k] = v
                self.var[k] = 1e-6
            else:
                diff = v - self.mean[k]
                self.mean[k] += self.alpha * diff
                self.var[k] = (1 - self.alpha) * (self.var[k] + self.alpha * diff * diff)