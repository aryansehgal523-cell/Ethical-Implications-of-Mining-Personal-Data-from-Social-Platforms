
import os
try:
    from diffprivlib.mechanisms import Laplace
    DP_AVAILABLE = True
except Exception:
    DP_AVAILABLE = False
import math


def apply_dp_to_prediction(pred, score, epsilon=1.0):
    """Apply a DP mechanism to the numeric score and optionally perturb the prediction.

    This is a placeholder: if diffprivlib is installed, use Laplace mechanism.
    Otherwise add a small noise to the score.
    """
    if DP_AVAILABLE:
        mech = Laplace(epsilon=epsilon, sensitivity=1.0)
        noisy_score = mech.randomise(score)
    else:
        # fallback: simple Laplace-like noise using epsilon
        b = 1.0 / (epsilon + 1e-9)
        noise = 0.0
        try:
            import random
            u = random.random() - 0.5
            noise = -b * math.copysign(1.0, u) * math.log(1 - 2 * abs(u))
        except Exception:
            noise = 0.0
        noisy_score = max(0.0, min(1.0, score + noise))

    # Optionally flip prediction if score crosses 0.5 after noise
    noisy_pred = 1 if noisy_score >= 0.5 else 0
    return noisy_pred, noisy_score
