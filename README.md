# Flask Weather App 🌦️

A weather dashboard built with **Python and Flask**, powered by the [Open-Meteo API](https://open-meteo.com/). Search for a location to view current weather conditions, hourly forecasts, and daily weather predictions.

## 📸 Application Preview

![Weather App Dashboard](static/images/page1.png)


![Weather App Dashboard](static/images/page2.png)

## ✨ Features

- Search weather by city and state.
- Display current weather conditions.
- View current temperature and feels-like temperature.
- Display wind speed and direction.
- Hourly weather forecast.
- Daily weather forecast.
- Dynamic backgrounds based on weather conditions.
- Responsive glassmorphism-inspired dashboard.
- Weather icons based on WMO weather codes.

## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| Open-Meteo API | Weather data and geocoding |
| Pandas | Weather data processing |
| HTML5 | Application structure |
| CSS3 | Styling and responsive design |
| Jinja2 | Dynamic HTML rendering |
| Docker | Application containerization |
| Git & GitHub | Version control |

## 🏗️ Project Structure

```text
weather-app/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
│
├── services/
│   ├── coordonnates_api.py
│   └── forecast_api.py
│
├── templates/
│   └── index.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    └── images/
        ├── clear-day.jpg
        ├── clear-night.jpg
        ├── cloudy.jpg
        ├── fog.jpg
        ├── rain.jpg
        ├── snow.jpg
        └── thunderstorm.jpg
```

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/David19-dev/flask-weather-app.git
cd flask-weather-app
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

Linux / macOS:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

## 🐳 Run with Docker

The application can also run inside a Docker container.

### 1. Build the Docker image

```bash
docker build -t flask-weather-app .
```

### 2. Run the container

```bash
docker run --name weather-container -p 5000:5000 flask-weather-app
```

### 3. Access the application

```text
http://localhost:5000
```

### 4. Stop the container

```bash
docker stop weather-container
```

To remove the stopped container:

```bash
docker rm weather-container
```

## ☁️ Weather API

This application uses [Open-Meteo](https://open-meteo.com/) for:

- Geocoding: converting location searches into geographical coordinates.
- Forecast: retrieving current, hourly, and daily weather information.

## 🏛️ Application Architecture

### 1. Flask Application — app.py
![Flask Application](architectures/architecture.png)

### 2. Geocoding Service — coordonnates_api.py
![Geocoding Workflow](architectures/workflow1.png)

### 3. Forecast Service — forecast_api.py
![Forecast Workflow](architectures/workflow2.png)

### 4. Overall
![Summeraize Workflow](architectures/workflows.png)

## 📚 What I Learned

Through this project, I practiced:

- Building a web application with Python and Flask.
- Integrating external REST APIs.
- Processing weather data with Pandas.
- Organizing application logic into separate service modules.
- Using Git and GitHub for version control.
- Creating Docker images and running containers.
- Managing Python dependencies with `requirements.txt`.

## 👨‍💻 Author

**David Taha**

- GitHub: [David19-dev](https://github.com/David19-dev)
- LinkedIn: [Jean David Taha](https://www.linkedin.com/in/jeandavid-taha/)

## 🚀 Future Improvements

The following enhancements are planned for future iterations of this project:

- [ ] **Automated CI/CD Pipeline:** Implement GitHub Actions to automate testing, Docker image building, and deployment.
- [ ] **Cloud Deployment:** Deploy the application to AWS using services such as EC2 or ECS.
- [ ] **Docker Image Registry:** Publish and manage Docker images using Amazon ECR or Docker Hub.
- [ ] **Automated Testing:** Add unit and integration tests using Pytest.
- [ ] **Weather Search History:** Allow users to view their previously searched locations.
- [ ] **Extended Weather Information:** Add additional weather metrics such as humidity, UV index, and air quality.
- [ ] **Application Monitoring:** Integrate logging and monitoring to track application health and performance.
- [ ] **Infrastructure as Code:** Explore Terraform to provision and manage cloud infrastructure.

---