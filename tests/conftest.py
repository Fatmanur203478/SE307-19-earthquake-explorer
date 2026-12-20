import sys
from pathlib import Path
import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


@pytest.fixture
def sample_df():
    return pd.DataFrame(
        [
            {
                "id": "eq1",
                "time": pd.Timestamp("2026-04-01T10:00:00Z"),
                "latitude": 38.42,
                "longitude": 27.14,
                "depth": 12.5,
                "mag": 4.8,
                "place": "15 km W of Izmir, Turkey",
                "country": "Türkiye",
                "region": None,
                "province": "Izmir",
            },
            {
                "id": "eq2",
                "time": pd.Timestamp("2026-04-02T23:45:00Z"),
                "latitude": 37.58,
                "longitude": 36.93,
                "depth": 18.0,
                "mag": 6.2,
                "place": "10 km N of Kahramanmaras, Turkey",
                "country": "Türkiye",
                "region": None,
                "province": "Kahramanmaras",
            },
            {
                "id": "eq3",
                "time": pd.Timestamp("2026-04-10T05:30:00Z"),
                "latitude": 38.45,
                "longitude": 27.10,
                "depth": 85.0,
                "mag": 5.3,
                "place": "20 km NW of Izmir, Turkey",
                "country": "Türkiye",
                "region": None,
                "province": "Izmir",
            },
            {
                "id": "eq4",
                "time": pd.Timestamp("2026-05-05T14:20:00Z"),
                "latitude": 35.68,
                "longitude": 139.69,
                "depth": 350.0,
                "mag": 7.1,
                "place": "40 km E of Tokyo, Japan",
                "country": "Japan",
                "region": "Japan region",
                "province": None,
            },
            {
                "id": "eq5",
                "time": pd.Timestamp("2026-05-15T08:00:00Z"),
                "latitude": 34.05,
                "longitude": -118.24,
                "depth": -1.2,
                "mag": 2.1,
                "place": "5 km S of Los Angeles, CA",
                "country": "United States",
                "region": "California",
                "province": None,
            },
        ]
    )
