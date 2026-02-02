import statistics

def calculate_stats(data):
    return {
        'min': min(data),
        'max': max(data),
        'mean': round(statistics.mean(data), 2),
        'median': statistics.median(data),
        'std_dev': round(statistics.stdev(data), 2)
    }
