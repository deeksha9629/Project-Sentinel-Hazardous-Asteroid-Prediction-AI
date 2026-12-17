PROJECT SENTINEL — SIMPLE WEBSITE

SETUP
1. Copy app.py, templates, static, and requirements.txt into your Project_Sentinel folder.
2. Ensure your saved model is at:
   saved_model/hazardous_asteroid_model.pkl
3. Open Anaconda Prompt and cd to your Project_Sentinel folder.
4. Install requirements:
   pip install -r requirements.txt
5. Run:
   python app.py
6. Open http://127.0.0.1:5000

The website expects the model's four features in this order:
relative_velocity, miss_distance, absolute_magnitude, estimated_diameter.

Use the model produced by your project notebook. The probability shown is the
model's hazardous-class score, not an official NASA impact probability.
