import numpy as np

def calculate(l1):
    if len(l1) != 9:
        raise ValueError("List must contain nine numbers.")
    
    calculations = {
        'mean': [],
        'variance': [],
        'standard deviation': [],
        'max': [],
        'min': [],
        'sum': []
    }
    
    arr = np.array(l1).reshape(3, 3)
    
    calculations['mean'] = [list(np.mean(arr, axis=0)),
                            list(np.mean(arr, axis=1)),
                            float(np.mean(arr))]
    
    calculations['variance'] = [list(np.var(arr, axis=0)),
                                list(np.var(arr, axis=1)),
                                float(np.var(arr))]
    
    calculations['standard deviation'] = [list(np.std(arr, axis=0)),
                                          list(np.std(arr, axis=1)),
                                          float(np.std(arr))]
    
    calculations['max'] = [list(np.max(arr, axis=0)),
                           list(np.max(arr, axis=1)),
                           int(np.max(arr))]
    
    calculations['min'] = [list(np.min(arr, axis=0)),
                           list(np.min(arr, axis=1)),
                           int(np.min(arr))]
    
    calculations['sum'] = [list(np.sum(arr, axis=0)),
                           list(np.sum(arr, axis=1)),
                           int(np.sum(arr))]
    
    return calculations
