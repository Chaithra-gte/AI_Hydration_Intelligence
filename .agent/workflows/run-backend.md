---
description: How to run the backend for AI Hydration Intelligence
---

To run the backend, follow these steps:

1. **Install Dependencies**:
   Open a terminal in the project root and run:
   ```powershell
   pip install fastapi uvicorn joblib pandas numpy scikit-learn
   ```

2. **Verify ML Models**:
   Ensure the following files exist in `backend/models/`:
   - `hydration_classifier.joblib`
   - `hydration_regressor.joblib`
   
   If they don't exist, run the training script:
   ```powershell
   python -m backend.ml_training.train_models
   ```

3. **Start the Server**:
   From the project root directory, run:
   ```powershell
   python -m backend.api.main
   ```
   Or via uvicorn directly:
   ```powershell
   uvicorn backend.api.main:app --reload
   ```

4. **Verify Running**:
   Open [http://localhost:8000/](http://localhost:8000/) in your browser. You should see a message saying "AI Hydration Intelligence API is running".
