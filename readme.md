# 🧠 Bank Marketing Prediction

This project uses a classic marketing dataset to predict whether a customer will subscribe to a term deposit based on various socio-economic and campaign-related features.

---

## 📊 Objective
Build and compare machine learning models to predict the target variable y (subscribed or not).

---

## 🧪 Project Goal

This mini project uses a real-world dataset to:
- Explore and clean the data
- Encode and prepare for modeling
- Train and compare Logistic Regression vs Random Forest
- Evaluate performance using classification metrics

Dataset: `bank-full.csv` from UCI Bank Marketing Dataset
Goal: Predict whether a client will subscribe to a term deposit.

---

## 🛠 Tech Stack
- Language: Python 3.10+
- Libraries: Pandas, Matplotlib, Seaborn, Scikit-learn, XGBoost
- Tools: Jupyter Notebook

---

## 📁 Folder Structure
- `data/`: Dataset (place `bank-full.csv` here)
- `notebooks/`: Analysis code
- `outputs/charts/`: EDA plots and model metrics
- `outputs/models/`: Trained models (pickle files)
- `presentation/`: Summary of findings in PDF

---

## 🚀 How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Open and run `notebooks/main.ipynb` in Jupyter or VS Code.

3. Review results and visualizations in the `outputs/` folder.

---

## 📊 Results
1. Random Forest outperformed Logistic Regression on recall & F1-score.
2. The dataset is highly imbalanced (88% no vs 12% yes).
3. Top predictive features:
   * duration (⚠️ leakage - should be excluded in real deployment)
   * balance (higher balances → more likely to subscribe)
   * poutcome (previous success strongly predicts subscription).

## 📈 Key Metrics

| Model               | Accuracy | Precision (Yes) | Recall (Yes) | F1 (Yes) |
|---------------------|----------|-----------------|--------------|----------|
| Logistic Regression | ~85%     | Lower           | Lower        | Lower    |
| Random Forest       | ~89%     | Better          | Better       | Better   |

---

## 📌 Insights
* Clients with higher balances and a previous successful outcome are more likely to subscribe.
* Duration has strong predictive power but is not valid for real-time prediction.
* Random Forest provides better handling of the dataset’s imbalance than Logistic Regression.

---

## 📈 Final Output
The model's performance and key insights are summarized in `presentation/bank_marketing_summary.pdf`.