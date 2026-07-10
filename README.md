# 🗺️ OSRM Routing

### Point-to-Point Route Calculation with Turn-by-Turn Directions

## 📌 Project Overview

This project calculates the road route between two geographic coordinates (origin and destination) using the **OSRM (Open Source Routing Machine)** API. It returns the full route geometry along with turn-by-turn directions.

## ⚙️ How It Works

1. **Input** — Takes origin and destination coordinates (latitude/longitude).
2. **Routing Request** — Sends a request to the OSRM routing engine with the two points.
3. **Route Calculation** — OSRM computes the optimal road route between the coordinates using its road network graph.
4. **Output** — Returns:
 - The route geometry (the path itself)
 - Turn-by-turn directions
 - Distance and estimated duration

## 🔧 Technologies Used

- **Python** — core logic and request handling
- **OSRM API** — routing engine for road network calculations

## 💡 What This Project Demonstrates

- Working with routing/navigation APIs
- Parsing and handling geospatial API responses
- Understanding of road network routing concepts (as opposed to straight-line distance)

## 📄 Status

Functional prototype — tested with sample coordinates (see `osrm_response.txt` for an example API response).

## 🔗 References

- [OSRM Project](http://project-osrm.org/)
- [OSRM API Documentation](http://project-osrm.org/docs/master/api/)
