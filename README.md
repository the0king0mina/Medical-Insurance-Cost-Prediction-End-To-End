# 🏥 End-to-End Medical Insurance Cost Prediction Project

## 🔍 Project Overview
This project focuses on building an intelligent system to **predict individual medical insurance costs** based on demographic and lifestyle factors using **Machine Learning**.  
The workflow includes **data preprocessing**, **feature encoding**, **model training**, and **deployment using Gradio** for easy interaction and testing.

---

## ⚙️ Challenge: Non-linear Relationships
The dataset contains mixed numerical and categorical features such as **age**, **BMI**, **region**, **smoking status**, and **number of dependents**.  
The main challenge was modeling the **non-linear relationships** between these factors and the insurance charges.  
To address this, multiple regression algorithms were evaluated — including **Linear Regression**, **Random Forest**, and **XGBoost** — and the best-performing model was selected based on **R²**, **MAE**, and **RMSE** scores.

---

## 🛠️ Tools & Technologies
- **Python** (Scikit-learn, Pandas, NumPy, Matplotlib, Seaborn, Joblib)  
- **Gradio** (for model deployment and interactive UI)  
- **Jupyter Notebook / Kaggle** (for experimentation and documentation)  
- **GitHub** (for version control and project sharing)

---

## 🚀 Model Deployment
A **Gradio app** was built where users can input key personal details (e.g., age, BMI, smoker status, etc.) and instantly receive a **predicted insurance cost 💰**.

---

## 📂 Project Structure
```
Medical_Insurance_Cost_Prediction/
├── notebook/
│   └── Medical_Insurance_Cost_Prediction_End_To_End.ipynb
├── app.py                 # Gradio deployment script
├── requirements.txt       # List of dependencies
├── README.md              # Project documentation
├── screen/                # Screenshots of the Gradio app
└── model.joblib           # Trained model (generated after training)
```

---

## ⚙️ Installation & Usage

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/USERNAME/Medical_Insurance_Cost_Prediction.git
cd Medical_Insurance_Cost_Prediction
```

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Gradio App
```bash
python app.py
```

Then open the local link shown in your terminal to access the web interface 🌐

---

## 📈 Model Evaluation
The model was evaluated using:
- **R² Score**: Measures how well the model fits the data  
- **Mean Absolute Error (MAE)**: Average of absolute differences between actual and predicted values  
- **Root Mean Squared Error (RMSE)**: Measures prediction error magnitude  

Visualization and error analysis are included in the notebook.

---

## 🧠 Future Improvements
- Add hyperparameter tuning with GridSearchCV  
- Deploy the app using Streamlit or Hugging Face Spaces  
- Integrate database for saving predictions and user info  
- Add explainability with SHAP or LIME  

---

## 👨‍💻 Developed By
**AI & Data Scientist — Mina Nabil Samir**  
*(Engineering for this notebook project)*

---

⭐ **If you like this project, don’t forget to star the repo on GitHub!**
