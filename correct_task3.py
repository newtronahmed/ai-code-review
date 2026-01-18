def average_valid_measurements(values):
    """
    Calculates the average of numeric measurements, ignoring None values.
    
    Only None values are treated as missing data and skipped. Any other 
    non-numeric value will raise an error to ensure data quality.
    
    Args:
        values: A list of measurements (int, float, or None)
        
    Returns:
        float: The average of all non-None values
        None: If all values are None or the list is empty
        
    Raises:
        TypeError: If values is not a list
        ValueError: If any non-None value cannot be converted to a number
    """
    if not isinstance(values, list):
        raise TypeError("values must be a list")
    total = 0
    count = 0
    for idx, value in enumerate(values):
        if value is None:
            continue
        if not isinstance(value, (int, float)):
            raise TypeError(f"value at index {idx} must be a number")
        total += float(value)
        count += 1
    if count == 0:
        return None
    return total / count