from enum import Enum
from dataclasses import dataclass, field
from typing import List, Dict, Tuple, Optional, Union

class TransportMode(Enum):
    WALKING = "walking"
    CYCLING = "cycling"
    DRIVING = "driving"
    BUS = "bus"
    TRAIN = "train"
    METRO = "metro"
    FLIGHT = "flight"
    TAXI = "taxi"
    # FERRY = "ferry"
    # RIDESHARE = "rideshare"

class RouteType(Enum):
    FASTEST = "fastest"
    SHORTEST = "shortest"
    CHEAPEST = "cheapest"
    SCENIC = "scenic"
    ECO_FRIENDLY = "eco_friendly"
    ACCESSIBLE = "accessible"

user_pref = {
    'flight': 1,
    'train': 1,
    'bus': 1,
    'metro': 1,
    'driving': 1,
    'taxi': 1,
}

@dataclass
class Coordinate:
    """Enhanced coordinate with elevation and accuracy"""
    latitude: float
    longitude: float
    elevation: Optional[float] = None
    accuracy: Optional[float] = None  # GPS accuracy in meters

    def to_tuple(self) -> Tuple[float, float]:
        return (self.latitude, self.longitude)

    def distance_to(self, other: 'Coordinate') -> float:
        """Calculate distance to another coordinate"""
        from geopy.distance import geodesic
        return geodesic(self.to_tuple(), other.to_tuple()).meters
    
@dataclass
class Location:
    """Enhanced location with rich metadata"""
    name: str
    coordinate: Coordinate
    address: str = ""
    location_type: str = "generic"  # station, airport, bus_stop, poi, etc.
    amenities: List[str] = field(default_factory=list)
    accessibility: Dict[str, bool] = field(default_factory=dict)
    operating_hours: Optional[Dict[str, str]] = None
    contact_info: Dict[str, str] = field(default_factory=dict)

def get_nearest_airport(location: Location) -> str:
    # Placeholder function to get the nearest airport
    return "Nearest Airport"


