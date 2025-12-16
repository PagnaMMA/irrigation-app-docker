from irrigation_model import IrrigationPredictor
import numpy as np

def main():
    print("Loading irrigation prediction model...")
    # Initialize predictor
    predictor = IrrigationPredictor()
    
    print("Model loaded successfully!")
    
    # Example : Prediction with probabilities
    temperature = 26.5
    rainfall = 110.0
    ph = 6.5
    moisture = 0.34
    nitrogen = 60.0
    potassium = 70.0
    phosphorous = 65.0
    carbon = 0.75
    soil = 'Loamy Soil'
    crop = 'Cotton'
    
    sample_input = [temperature, rainfall, ph, moisture, nitrogen, potassium, phosphorous, carbon, soil, crop]
    
    predictor.display_result(sample_input)
    
    print("\nApplication completed successfully!")

if __name__ == "__main__":
    main()