import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    std_dev = float(np.std(x, ddof=1))
    variance = std_dev**2
    return {"variance": variance, "standard_deviation": std_dev}
    pass