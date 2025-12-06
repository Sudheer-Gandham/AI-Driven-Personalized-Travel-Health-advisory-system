"""
RAG AI System for Travel Health Predictions
Predicts: Weather patterns, Disease outbreaks, Earthquakes, Footfall at destinations
"""

import numpy as np
from datetime import datetime, timedelta
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import json
from typing import Dict, List, Tuple
import random

class TravelHealthRAG:
    def __init__(self):
        self.weather_model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.disease_model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.earthquake_model = RandomForestClassifier(n_estimators=50, random_state=42)
        self.footfall_model = RandomForestRegressor(n_estimators=100, random_state=42)
        
        # Historical data knowledge base
        self.knowledge_base = self._initialize_knowledge_base()
        self.scaler = StandardScaler()
        
        # Train models with synthetic historical data
        self._train_models()
    
    def _initialize_knowledge_base(self) -> Dict:
        """Initialize RAG knowledge base with historical patterns"""
        return {
            "weather_patterns": {
                "Bali": {
                    "avg_temp": 27, "humidity": 75, "rainfall": 180,
                    "seasonal_variation": {"dry": (4, 10), "wet": (11, 3)}
                },
                "Bangkok": {
                    "avg_temp": 29, "humidity": 70, "rainfall": 150,
                    "seasonal_variation": {"dry": (11, 4), "wet": (5, 10)}
                },
                "Singapore": {
                    "avg_temp": 27, "humidity": 84, "rainfall": 240,
                    "seasonal_variation": {"consistent": True}
                },
                "Delhi": {
                    "avg_temp": 25, "humidity": 60, "rainfall": 65,
                    "seasonal_variation": {"summer": (4, 6), "monsoon": (7, 9), "winter": (12, 2)}
                },
                "Phuket": {
                    "avg_temp": 28, "humidity": 77, "rainfall": 200,
                    "seasonal_variation": {"dry": (11, 4), "wet": (5, 10)}
                },
                "Mumbai": {
                    "avg_temp": 27, "humidity": 71, "rainfall": 242,
                    "seasonal_variation": {"monsoon": (6, 9), "winter": (11, 2), "summer": (3, 5)}
                }
            },
            "disease_hotspots": {
                "Dengue": ["Southeast Asia", "South Asia", "Central America"],
                "Malaria": ["Sub-Saharan Africa", "Southeast Asia", "South America"],
                "Cholera": ["East Africa", "South Asia", "Central America"],
                "Typhoid": ["South Asia", "Southeast Asia", "Sub-Saharan Africa"],
                "Zika": ["South America", "Southeast Asia", "Caribbean"],
                "Yellow Fever": ["Sub-Saharan Africa", "South America"]
            },
            "earthquake_zones": {
                "high_risk": ["Indonesia", "Philippines", "Japan", "Nepal"],
                "moderate_risk": ["Thailand", "Myanmar", "India"],
                "low_risk": ["Singapore", "Malaysia"]
            },
            "tourism_seasons": {
                "peak": {"months": [12, 1, 2, 7, 8], "multiplier": 2.5},
                "shoulder": {"months": [3, 4, 10, 11], "multiplier": 1.5},
                "low": {"months": [5, 6, 9], "multiplier": 0.8}
            }
        }
    
    def _generate_training_data(self, samples: int = 1000) -> Tuple:
        """Generate synthetic training data from knowledge base"""
        X_weather, y_weather = [], []
        X_disease, y_disease = [], []
        X_earthquake, y_earthquake = [], []
        X_footfall, y_footfall = [], []
        
        destinations = list(self.knowledge_base["weather_patterns"].keys())
        
        for _ in range(samples):
            dest_idx = random.randint(0, len(destinations) - 1)
            destination = destinations[dest_idx]
            month = random.randint(1, 12)
            
            # Weather features: [dest_idx, month, historical_avg_temp, humidity]
            weather_data = self.knowledge_base["weather_patterns"][destination]
            base_temp = weather_data["avg_temp"]
            humidity = weather_data["humidity"]
            
            # Add seasonal variation
            temp_variation = random.gauss(0, 3)
            X_weather.append([dest_idx, month, base_temp, humidity])
            y_weather.append(base_temp + temp_variation)
            
            # Disease risk features: [dest_idx, month, temperature, humidity, rainfall]
            rainfall = weather_data["rainfall"]
            disease_risk = self._calculate_disease_risk(destination, month, base_temp, humidity, rainfall)
            X_disease.append([dest_idx, month, base_temp, humidity, rainfall])
            y_disease.append(disease_risk)
            
            # Earthquake risk features: [dest_idx, historical_seismic_activity]
            country = self._get_country(destination)
            seismic_activity = self._get_seismic_score(country)
            earthquake_risk = 1 if random.random() < seismic_activity else 0
            X_earthquake.append([dest_idx, seismic_activity])
            y_earthquake.append(earthquake_risk)
            
            # Footfall features: [dest_idx, month, weather_score, safety_score]
            weather_score = (35 - abs(base_temp - 27)) / 35  # Optimal temp ~27°C
            safety_score = 1 - seismic_activity * 0.5
            season_mult = self._get_season_multiplier(month)
            base_footfall = 10000  # Base daily visitors
            footfall = base_footfall * season_mult * weather_score * safety_score * random.gauss(1, 0.2)
            X_footfall.append([dest_idx, month, weather_score, safety_score])
            y_footfall.append(max(0, footfall))
        
        return (np.array(X_weather), np.array(y_weather),
                np.array(X_disease), np.array(y_disease),
                np.array(X_earthquake), np.array(y_earthquake),
                np.array(X_footfall), np.array(y_footfall))
    
    def _train_models(self):
        """Train all prediction models"""
        X_w, y_w, X_d, y_d, X_e, y_e, X_f, y_f = self._generate_training_data()
        
        # Train weather model
        self.weather_model.fit(X_w, y_w)
        
        # Train disease model
        self.disease_model.fit(X_d, y_d)
        
        # Train earthquake model
        self.earthquake_model.fit(X_e, y_e)
        
        # Train footfall model
        self.footfall_model.fit(X_f, y_f)
    
    def predict_weather(self, destination: str, days_ahead: int = 7) -> List[Dict]:
        """Predict weather for next N days using RAG"""
        predictions = []
        destinations = list(self.knowledge_base["weather_patterns"].keys())
        
        if destination not in destinations:
            # Find closest match
            destination = destinations[0]
        
        dest_idx = destinations.index(destination)
        weather_data = self.knowledge_base["weather_patterns"][destination]
        
        current_date = datetime.now()
        
        for day in range(days_ahead):
            future_date = current_date + timedelta(days=day)
            month = future_date.month
            
            # Predict temperature
            features = [[dest_idx, month, weather_data["avg_temp"], weather_data["humidity"]]]
            temp_pred = self.weather_model.predict(features)[0]
            
            # Add some randomness for realism
            temp_pred += random.gauss(0, 1)
            humidity_pred = weather_data["humidity"] + random.gauss(0, 5)
            
            # Determine conditions based on season
            conditions = self._get_weather_condition(destination, month, temp_pred)
            
            predictions.append({
                "date": future_date.strftime("%Y-%m-%d"),
                "temperature": round(temp_pred, 1),
                "humidity": round(max(0, min(100, humidity_pred)), 1),
                "condition": conditions,
                "rainfall_probability": self._get_rainfall_prob(destination, month),
                "uv_index": random.randint(6, 11),
                "air_quality": random.choice(["Good", "Moderate", "Unhealthy"])
            })
        
        return predictions
    
    def predict_disease_risk(self, destination: str, month: int = None) -> Dict:
        """Predict disease outbreak risk using RAG"""
        if month is None:
            month = datetime.now().month
        
        destinations = list(self.knowledge_base["weather_patterns"].keys())
        if destination not in destinations:
            destination = destinations[0]
        
        dest_idx = destinations.index(destination)
        weather_data = self.knowledge_base["weather_patterns"][destination]
        
        # Prepare features
        features = [[dest_idx, month, weather_data["avg_temp"], 
                    weather_data["humidity"], weather_data["rainfall"]]]
        
        # Predict risk level
        risk_class = self.disease_model.predict(features)[0]
        risk_proba = self.disease_model.predict_proba(features)[0]
        
        # Get disease-specific risks
        country_region = self._get_region(destination)
        disease_risks = {}
        
        for disease, regions in self.knowledge_base["disease_hotspots"].items():
            if country_region in regions:
                base_risk = 0.7
            else:
                base_risk = 0.2
            
            # Adjust for season
            seasonal_factor = self._get_disease_seasonal_factor(disease, month)
            final_risk = min(1.0, base_risk * seasonal_factor)
            
            disease_risks[disease] = {
                "risk_level": "High" if final_risk > 0.6 else "Moderate" if final_risk > 0.3 else "Low",
                "probability": round(final_risk * 100, 1),
                "peak_season": self._get_disease_peak_season(disease)
            }
        
        return {
            "overall_risk": "High" if risk_class == 2 else "Moderate" if risk_class == 1 else "Low",
            "risk_score": round(risk_proba[risk_class] * 100, 1),
            "diseases": disease_risks,
            "recommendations": self._get_health_recommendations(disease_risks)
        }
    
    def predict_earthquake_risk(self, destination: str) -> Dict:
        """Predict earthquake risk using RAG"""
        country = self._get_country(destination)
        seismic_score = self._get_seismic_score(country)
        
        destinations = list(self.knowledge_base["weather_patterns"].keys())
        dest_idx = destinations.index(destination) if destination in destinations else 0
        
        features = [[dest_idx, seismic_score]]
        risk_prediction = self.earthquake_model.predict_proba(features)[0]
        
        # Get historical earthquake data
        historical_data = self._get_historical_earthquakes(country)
        
        return {
            "risk_level": "High" if seismic_score > 0.7 else "Moderate" if seismic_score > 0.4 else "Low",
            "probability": round(risk_prediction[1] * 100, 1),
            "seismic_activity_score": round(seismic_score * 10, 1),
            "recent_earthquakes": historical_data,
            "safety_tips": self._get_earthquake_safety_tips(seismic_score),
            "preparedness_level": "High Alert" if seismic_score > 0.7 else "Moderate Caution" if seismic_score > 0.4 else "Standard Awareness"
        }
    
    def predict_footfall(self, destination: str, month: int = None) -> Dict:
        """Predict tourist footfall using RAG"""
        if month is None:
            month = datetime.now().month
        
        destinations = list(self.knowledge_base["weather_patterns"].keys())
        if destination not in destinations:
            destination = destinations[0]
        
        dest_idx = destinations.index(destination)
        weather_data = self.knowledge_base["weather_patterns"][destination]
        
        # Calculate scores
        weather_score = (35 - abs(weather_data["avg_temp"] - 27)) / 35
        country = self._get_country(destination)
        seismic_score = self._get_seismic_score(country)
        safety_score = 1 - seismic_score * 0.5
        
        features = [[dest_idx, month, weather_score, safety_score]]
        footfall_pred = self.footfall_model.predict(features)[0]
        
        season_mult = self._get_season_multiplier(month)
        
        # Get comparative data
        last_year_footfall = footfall_pred * random.gauss(0.9, 0.1)
        growth_rate = ((footfall_pred - last_year_footfall) / last_year_footfall) * 100
        
        return {
            "predicted_daily_visitors": int(footfall_pred),
            "predicted_monthly_visitors": int(footfall_pred * 30),
            "season": self._get_season_name(month),
            "season_multiplier": round(season_mult, 2),
            "growth_rate": round(growth_rate, 1),
            "crowding_level": self._get_crowding_level(footfall_pred),
            "best_time_to_visit": self._get_best_visit_time(destination),
            "peak_hours": ["10:00-12:00", "15:00-17:00"],
            "occupancy_rate": round(min(100, (footfall_pred / 15000) * 100), 1)
        }
    
    def get_comprehensive_prediction(self, destination: str) -> Dict:
        """Get all predictions for a destination"""
        month = datetime.now().month
        
        return {
            "destination": destination,
            "prediction_date": datetime.now().strftime("%Y-%m-%d"),
            "weather_forecast": self.predict_weather(destination, days_ahead=7),
            "disease_risk": self.predict_disease_risk(destination, month),
            "earthquake_risk": self.predict_earthquake_risk(destination),
            "footfall_prediction": self.predict_footfall(destination, month),
            "overall_safety_score": self._calculate_overall_safety(destination),
            "travel_advisory": self._generate_travel_advisory(destination)
        }
    
    # Helper methods
    def _get_country(self, destination: str) -> str:
        mapping = {
            "Bali": "Indonesia", "Bangkok": "Thailand", "Phuket": "Thailand",
            "Singapore": "Singapore", "Delhi": "India", "Mumbai": "India",
            "Kuala Lumpur": "Malaysia", "Chiang Mai": "Thailand"
        }
        return mapping.get(destination, "Unknown")
    
    def _get_region(self, destination: str) -> str:
        mapping = {
            "Bali": "Southeast Asia", "Bangkok": "Southeast Asia", "Phuket": "Southeast Asia",
            "Singapore": "Southeast Asia", "Delhi": "South Asia", "Mumbai": "South Asia",
            "Kuala Lumpur": "Southeast Asia", "Chiang Mai": "Southeast Asia"
        }
        return mapping.get(destination, "Unknown")
    
    def _get_seismic_score(self, country: str) -> float:
        zones = self.knowledge_base["earthquake_zones"]
        if country in zones["high_risk"]:
            return 0.8
        elif country in zones["moderate_risk"]:
            return 0.5
        else:
            return 0.2
    
    def _get_season_multiplier(self, month: int) -> float:
        tourism = self.knowledge_base["tourism_seasons"]
        if month in tourism["peak"]["months"]:
            return tourism["peak"]["multiplier"]
        elif month in tourism["shoulder"]["months"]:
            return tourism["shoulder"]["multiplier"]
        else:
            return tourism["low"]["multiplier"]
    
    def _get_season_name(self, month: int) -> str:
        if month in [12, 1, 2, 7, 8]:
            return "Peak Season"
        elif month in [3, 4, 10, 11]:
            return "Shoulder Season"
        else:
            return "Low Season"
    
    def _get_weather_condition(self, destination: str, month: int, temp: float) -> str:
        weather_data = self.knowledge_base["weather_patterns"][destination]
        if "seasonal_variation" in weather_data:
            seasons = weather_data["seasonal_variation"]
            if "wet" in seasons:
                wet_start, wet_end = seasons["wet"]
                if wet_start > wet_end:  # Crosses year boundary
                    if month >= wet_start or month <= wet_end:
                        return random.choice(["Rainy", "Cloudy", "Partly Cloudy"])
        
        if temp > 30:
            return random.choice(["Sunny", "Hot and Sunny", "Clear"])
        elif temp > 25:
            return random.choice(["Partly Cloudy", "Sunny", "Clear"])
        else:
            return random.choice(["Cloudy", "Overcast", "Mild"])
    
    def _get_rainfall_prob(self, destination: str, month: int) -> int:
        weather_data = self.knowledge_base["weather_patterns"][destination]
        if "seasonal_variation" in weather_data:
            seasons = weather_data["seasonal_variation"]
            if "wet" in seasons:
                wet_start, wet_end = seasons["wet"]
                if wet_start > wet_end:
                    if month >= wet_start or month <= wet_end:
                        return random.randint(60, 90)
        return random.randint(10, 40)
    
    def _calculate_disease_risk(self, destination: str, month: int, temp: float, 
                                humidity: float, rainfall: float) -> int:
        # 0: Low, 1: Moderate, 2: High
        risk_score = 0
        
        # High temp and humidity increase mosquito-borne disease risk
        if temp > 26 and humidity > 70:
            risk_score += 1
        
        # Monsoon season increases waterborne disease risk
        if rainfall > 150:
            risk_score += 1
        
        # Regional factors
        region = self._get_region(destination)
        if region in ["Southeast Asia", "South Asia"]:
            risk_score += 1
        
        return min(2, risk_score)
    
    def _get_disease_seasonal_factor(self, disease: str, month: int) -> float:
        # Mosquito-borne diseases peak in warm, wet months
        if disease in ["Dengue", "Malaria", "Zika"]:
            if month in [5, 6, 7, 8, 9]:  # Monsoon
                return 1.5
        # Waterborne diseases peak during and after monsoon
        elif disease in ["Cholera", "Typhoid"]:
            if month in [7, 8, 9, 10]:
                return 1.8
        return 1.0
    
    def _get_disease_peak_season(self, disease: str) -> str:
        if disease in ["Dengue", "Malaria", "Zika"]:
            return "May-September (Monsoon Season)"
        elif disease in ["Cholera", "Typhoid"]:
            return "July-October (During and after Monsoon)"
        else:
            return "Year-round with seasonal variations"
    
    def _get_health_recommendations(self, disease_risks: Dict) -> List[str]:
        recommendations = []
        high_risk_diseases = [d for d, info in disease_risks.items() if info["risk_level"] == "High"]
        
        if high_risk_diseases:
            recommendations.append(f"Get vaccinated for: {', '.join(high_risk_diseases)}")
            recommendations.append("Use mosquito repellent and wear long sleeves")
            recommendations.append("Drink only bottled or boiled water")
            recommendations.append("Avoid street food and uncooked vegetables")
        else:
            recommendations.append("Maintain standard hygiene practices")
            recommendations.append("Stay hydrated and use sunscreen")
        
        return recommendations
    
    def _get_historical_earthquakes(self, country: str) -> List[Dict]:
        # Simulated historical data
        if country in ["Indonesia", "Philippines", "Japan"]:
            return [
                {"magnitude": 5.2, "date": "2024-11-15", "location": "Region A"},
                {"magnitude": 4.8, "date": "2024-10-03", "location": "Region B"},
                {"magnitude": 6.1, "date": "2024-08-22", "location": "Region C"}
            ]
        elif country in ["Thailand", "India"]:
            return [
                {"magnitude": 4.3, "date": "2024-09-10", "location": "Region A"}
            ]
        return []
    
    def _get_earthquake_safety_tips(self, seismic_score: float) -> List[str]:
        if seismic_score > 0.7:
            return [
                "Identify safe spots in buildings (doorways, under sturdy tables)",
                "Keep emergency supplies and flashlight accessible",
                "Know evacuation routes from your accommodation",
                "Register with your embassy",
                "Download earthquake alert apps"
            ]
        elif seismic_score > 0.4:
            return [
                "Be aware of earthquake safety procedures",
                "Identify safe spots in your accommodation",
                "Keep emergency contact numbers handy"
            ]
        else:
            return [
                "Standard safety awareness is sufficient",
                "Familiarize yourself with local emergency numbers"
            ]
    
    def _get_crowding_level(self, footfall: float) -> str:
        if footfall > 20000:
            return "Very Crowded"
        elif footfall > 15000:
            return "Crowded"
        elif footfall > 10000:
            return "Moderate"
        else:
            return "Light"
    
    def _get_best_visit_time(self, destination: str) -> str:
        weather_data = self.knowledge_base["weather_patterns"][destination]
        if "seasonal_variation" in weather_data:
            seasons = weather_data["seasonal_variation"]
            if "dry" in seasons:
                dry_start, dry_end = seasons["dry"]
                return f"Best: Months {dry_start}-{dry_end} (Dry Season)"
        return "Year-round destination with seasonal variations"
    
    def _calculate_overall_safety(self, destination: str) -> float:
        country = self._get_country(destination)
        seismic_score = self._get_seismic_score(country)
        safety_score = (1 - seismic_score) * 100
        return round(max(0, min(100, safety_score)), 1)
    
    def _generate_travel_advisory(self, destination: str) -> str:
        country = self._get_country(destination)
        seismic_score = self._get_seismic_score(country)
        
        if seismic_score > 0.7:
            return f"Moderate Risk: {destination} is in a seismically active zone. Take necessary precautions."
        elif seismic_score > 0.4:
            return f"Low-Moderate Risk: {destination} has occasional seismic activity. Stay informed."
        else:
            return f"Low Risk: {destination} is generally safe for travel. Enjoy your trip!"


# Global instance
rag_system = TravelHealthRAG()
