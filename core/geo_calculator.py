from math import radians, sin, cos, sqrt, atan2

def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Công thức Haversine
    d = 2 * r arc sin( sqrt( sin**2(delta(p)/2) + cos(p1) * cos(p2) * sin**2(delta(lamb)/2) ) )
    """
    avg_radius = 6371
    lat1 = radians(lat1)
    lon1 = radians(lon1)
    lat2 = radians(lat2)
    lon2 = radians(lon2)

    distance_lat = lat2 - lat1
    distance_lon = lon2 - lon1

    arc = sin(distance_lat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(distance_lon / 2) ** 2
    central_angle = 2 * atan2(sqrt(arc), sqrt(1 - arc))

    distance = central_angle * avg_radius
    return distance