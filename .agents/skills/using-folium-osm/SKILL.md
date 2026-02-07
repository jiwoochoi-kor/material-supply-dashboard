---
name: using-folium-osm
description: Create interactive maps in Python using Folium and OpenStreetMap data. Covers map creation, markers, layers, and geospatial data visualization.
---

# Using Folium and OpenStreetMap

A comprehensive guide for creating interactive maps with Folium and OSM data in Python applications.

## When to activate

Activate this skill when:
- Visualizing geospatial data on maps
- Creating interactive dashboards with map components
- Plotting location markers, routes, or regions
- Analyzing geographic distributions (heatmaps, choropleths)

## Quick routing

**Need a basic map?** → `create_simple_map`
**Adding points of interest?** → `add_markers`
**Visualizing data density?** → `create_heatmap`
**SHOWING REGIONS/AREAS?** → `create_choropleth`

## Skill map

| Topic | Description |
|-------|-------------|
| **Installation** | `pip install folium` |
| **Basic Map** | Initializing `folium.Map` with coordinates and zoom |
| **Markers** | Adding `folium.Marker`, `folium.CircleMarker`, customizable icons |
| **Popups & Tooltips** | Adding interactive info windows to markers |
| **Layers** | Using `folium.LayerControl` to toggle map features |
| **GeoJSON** | Overlaying GeoJSON data for boundaries and paths |
| **Choropleth** | Coloring regions based on data values |
| **Heatmaps** | Visualizing point density using `folium.plugins.HeatMap` |

## Common Patterns

### 1. Basic Map Setup
```python
import folium

# Create a map centered at specific coordinates
m = folium.Map(location=[37.5665, 126.9780], zoom_start=13) # Seoul coordinates
```

### 2. Adding Markers
```python
# Add a marker with popup and tooltip
folium.Marker(
    [37.5665, 126.9780],
    popup="<b>Seoul City Hall</b>",
    tooltip="Click for more info",
    icon=folium.Icon(color="blue", icon="info-sign")
).add_to(m)
```

### 3. Saving the Map
```python
m.save("map.html")
# Or display in Streamlit
# st_folium(m, width=725)
```

## Best Practices

- **Performance**: For large datasets (thousands of points), use `FastMarkerCluster` or `HeatMap` instead of individual markers.
- **Data Security**: Be careful when embedding sensitive location data in public-facing HTML maps.
- **Coordinate System**: Folium uses Latitude/Longitude (WGS84). Ensure your data is in the correct projection.

## Resources

- [Folium Documentation](https://python-visualization.github.io/folium/)
- [OpenStreetMap](https://www.openstreetmap.org/)
