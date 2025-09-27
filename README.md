# 🛣️ Delhi Pothole Detection & Traffic Simulation 🚗💥

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![MATLAB](https://img.shields.io/badge/MATLAB-R2014+-orange.svg)](https://www.mathworks.com/products/matlab.html)
[![SUMO](https://img.shields.io/badge/SUMO-1.12+-green.svg)](https://sumo.dlr.de/)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-red.svg)](https://github.com/ultralytics/ultralytics)

> **Revolutionizing Urban Mobility**: AI-powered pothole detection meets microscopic traffic simulation for smarter, safer roads in Delhi!

## 🌟 Overview

This cutting-edge project combines **Artificial Intelligence**, **Traffic Simulation**, and **Geospatial Analysis** to tackle one of Delhi's biggest challenges: pothole-ridden roads and their impact on traffic flow. By integrating YOLOv8 for real-time pothole detection, SUMO for realistic vehicle simulations, and MATLAB for advanced road network visualization, we create a comprehensive system that not only detects road anomalies but also predicts their effects on urban mobility.

### 🎯 Key Objectives
- Detect potholes from street-level images using state-of-the-art computer vision
- Simulate realistic traffic patterns in Delhi's complex road network
- Visualize road anomalies and vehicle behaviors with stunning 3D graphics
- Provide actionable insights for urban planners and transportation authorities

## 🚀 Features

### 🤖 AI-Powered Detection
- **YOLOv8 Integration**: Train custom models on pothole datasets
- **Real-time Detection**: Process images/videos for instant pothole identification
- **Geo-tagged Results**: Link detections to precise GPS coordinates
- **GUI Interface**: User-friendly app for uploading and analyzing images

### 🚦 Microscopic Traffic Simulation
- **SUMO Integration**: Realistic vehicle dynamics and traffic flow modeling
- **Obstacle Avoidance**: Vehicles intelligently navigate around potholes
- **Delhi Road Network**: Accurate representation of local highways and intersections
- **Performance Metrics**: Analyze traffic congestion, travel times, and safety

### 📊 Advanced Visualization
- **3D Road Networks**: Curved highways, multi-lane roads, and intersections
- **Anomaly Mapping**: Potholes, barricades, and construction zones
- **Vehicle Animation**: Smooth movement simulation with Indian driving patterns
- **Interactive Maps**: Zoom, pan, and inspect road conditions

### 🌍 Data & Integration
- **OSM Processing**: Convert OpenStreetMap data to simulation-ready formats
- **Mapillary Integration**: Download and process street-level imagery
- **GeoJSON Export**: Standardized geospatial data for further analysis
- **CSV Anomaly Data**: Structured datasets for machine learning

## 🛠️ Installation

### Prerequisites
- **Python 3.8+** with pip
- **MATLAB R2014+** (for visualization)
- **SUMO 1.12+** (traffic simulator)
- **Git** for version control

### Quick Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/your-username/delhi-pothole-simulation.git
   cd delhi-pothole-simulation
   ```

2. **Install Python Dependencies**
   ```bash
   pip install torch torchvision ultralytics sumolib geopandas folium matplotlib numpy
   ```

3. **Install SUMO**
   - Download from [SUMO Official Site](https://sumo.dlr.de/docs/Installing/index.html)
   - Add SUMO to your system PATH

4. **Verify MATLAB Installation**
   - Ensure MATLAB is accessible from command line
   - Required toolboxes: MATLAB (basic), Statistics and Machine Learning (optional)

## 🎮 Usage

### 1. Train Pothole Detection Model
```bash
python train.py
```
Train YOLOv8 on custom pothole dataset for maximum accuracy.

### 2. Interactive Detection GUI
```bash
python gui.py
```
Launch the graphical interface to upload images and view real-time detections.

### 3. Run Traffic Simulation
```bash
python sumos.py
```
Simulate Delhi traffic with integrated pothole obstacles.

### 4. MATLAB Visualization
Open MATLAB and run:
```matlab
run('matlab/main.m')
```
Experience stunning 3D road networks with animated vehicles and anomalies.

### 5. Download Street Imagery
```bash
python mapillary_download.py
```
Fetch high-quality street-level images for dataset expansion.

## 📁 Project Structure

```
delhi-pothole-simulation/
├── 📊 data/                    # Datasets and images
├── 🧮 matlab/                  # MATLAB simulation scripts
│   ├── main.m                  # Main demo simulation
│   ├── import_osm.m            # OSM data import
│   ├── add_anomalies.m         # Add road anomalies
│   ├── simulate_indian_drivers.m # Vehicle behavior simulation
│   └── visualize_results.m     # 3D visualization
├── 🚗 osm_network.net.xml      # SUMO road network
├── 🛤️ routes.rou.xml           # SUMO vehicle routes
├── ⚙️ sumo_config.sumocfg       # SUMO configuration
├── 🕳️ potholes.add.xml         # Pothole obstacles for SUMO
├── 🤖 pothole_detector.pt       # Trained YOLO model
├── 🖥️ gui.py                    # Detection GUI
├── 🚀 sumos.py                  # SUMO integration
├── 🎯 train.py                  # Model training
├── 📈 test_accuracy.py          # Model evaluation
├── 🗺️ delhi.osm                 # Raw OSM data
├── 📍 detections.geojson        # Detection results
├── 📋 data.yaml                 # Dataset configuration
├── 🔒 .gitignore                # Git ignore rules
└── 📖 README.md                 # This file!
```

## 🔬 Technical Details

### AI Pipeline
- **Model**: YOLOv8 nano/small/large variants
- **Dataset**: Custom pothole images with bounding boxes
- **Augmentation**: Rotation, scaling, brightness adjustments
- **Metrics**: mAP@0.5, precision, recall, F1-score

### Simulation Parameters
- **Network**: Delhi road network (lat: 28.60-28.65, lon: 77.20-77.25)
- **Vehicles**: 50-200 cars with realistic speed profiles
- **Anomalies**: Potholes, barricades, construction zones
- **Time Steps**: 1000+ simulation steps for comprehensive analysis

### Visualization Features
- **3D Rendering**: Curved roads, elevation mapping
- **Color Coding**: Road types, anomaly severity
- **Animation**: Smooth vehicle movement with collision avoidance
- **Export**: High-resolution images and videos

## 🤝 Contributing

We welcome contributions from developers, researchers, and urban planners!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-improvement`)
3. Commit your changes (`git commit -m 'Add amazing improvement'`)
4. Push to the branch (`git push origin feature/amazing-improvement`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 for Python code
- Use meaningful commit messages
- Add docstrings and comments
- Test thoroughly before submitting

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Ultralytics** for YOLOv8 implementation
- **DLR** for SUMO traffic simulator
- **OpenStreetMap** contributors for geospatial data
- **Mapillary** for street-level imagery
- **Delhi Government** for open data initiatives

## 📞 Contact

For questions, collaborations, or deployment inquiries:
- 📧 Email: your-email@example.com
- 🐛 Issues: [GitHub Issues](https://github.com/your-username/delhi-pothole-simulation/issues)
- 💡 Discussions: [GitHub Discussions](https://github.com/your-username/delhi-pothole-simulation/discussions)

---

**Made with ❤️ for safer roads and smarter cities in Delhi! 🇮🇳**
