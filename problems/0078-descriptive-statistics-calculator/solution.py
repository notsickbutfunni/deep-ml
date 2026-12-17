import numpy as np
from collections import Counter

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    # Y0our code here
    mean = np.mean(data)
    median = np.median(data)
    mode = Counter(data).most_common(1)[0][0]
    variance = (np.std(data))**2
    standard_deviation = np.std(data)
    tf_per = np.percentile(data,25)
    fif_per = np.percentile(data,50)
    sf_per = np.percentile(data,75)
    interquartile_range = sf_per - tf_per
    ans = { "mean" : mean,
            "median" : median,
            "mode" : mode,
            "variance" : variance,
            "standard_deviation" : standard_deviation,
            "25th_percentile" : tf_per,
            "50th_percentile" : fif_per,
            "75th_percentile" : sf_per,
            "interquartile_range" : interquartile_range
        }
    return ans