# 📘 Data Science Mini Project - Beginner Notes

---

## 🧩 What is `.ipynb`?

`.ipynb` stands for **IPython Notebook**. It's used by **Jupyter Notebook** to:
- Write and run code in sections ("cells")
- Add explanations and images
- Visualize data
- Run code step-by-step without restarting, so free to experimenting. It won't change original CSV file
- If want to save the changed file use
  ```python
  df.to_csv("cleaned_file.csv", index=False)
  ```
⚠️ Just Be Aware:
- Order matters. If you run cells out of order, your variables might not behave as expected.
- If you're not sure what's stored in memory, you can click Kernel → Restart & Run All to start fresh.
- It’s like a digital lab notebook for coding + notes together.

---

## 🧠 Step-by-Step Cell Explanation

### 📦 1. Import Libraries
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
```

**What it does:**
Loads all tools you'll need:
- `pandas` → handle data
- `matplotlib` & `seaborn` → charts
- `LabelEncoder` → turn text into numbers
- `train_test_split` → divide data into training/testing
- `LogisticRegression` → build ML model
- `classification_report` → check model results

---

### 📂 2. Load the Dataset
```python
df = pd.read_csv('data/bank-full.csv', sep=';')
```
Loads the CSV file into a table (`DataFrame`).

---

### 👀 3. Preview Data
```python
df.head()
```
Shows the first 5 rows.

---

### 🧹 4. Preprocessing - Convert Text to Numbers
```python
le = LabelEncoder()
df['job'] = le.fit_transform(df['job'])
```
Turns text like `'admin'`, `'student'` into `0`, `1`, etc.

---

### ✂️ 5. Split Data
```python
X = df.drop('y', axis=1)
y = df['y']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
```
Splits data into:
- Inputs (`X`) and Output (`y`)
- 80% training, 20% testing

---

### 🤖 6. Train Model
```python
model = LogisticRegression()
model.fit(X_train, y_train)
```
Teaches the model how to predict the result.

---

### 📊 7. Evaluate Model
```python
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))
```
Prints accuracy, precision, and recall.

---

## 📚 Mini Glossary

| Term/Function              | Description                                     |
|----------------------------|-------------------------------------------------|
| `pd`                       | Short for pandas (data tools)                   |
| `df`                       | DataFrame (like an Excel table)                 |
| `df.head()`                | First 5 rows of data                            |
| `df.info()`                | Summary: data types, missing values             |
| `LabelEncoder()`           | Converts text to numbers                        |
| `fit_transform()`          | Fits encoder + transforms data                  |
| `drop()`                   | Removes a column/row                            |
| `axis=1`                   | Column (use `axis=0` for rows)                  |
| `train_test_split()`       | Splits data into training/testing               |
| `LogisticRegression()`     | Predicts Yes/No (0 or 1) outcomes               |
| `fit()`                    | Trains the model                                |
| `predict()`                | Makes predictions                               |
| `classification_report()`  | Shows how well the model performed              |
| `plt`, `sns`               | For drawing charts                              |

---

# 🧼 Data Cleaning & Preprocessing Guide

---

## 🛑 How to Handle Missing Values?
Use:
```python
df.isnull().sum()
```

---

### 🔍 Decide whether to:

1. Fill (Impute):
- Numbers:
  ```python
  df['age'].fillna(df['age'].mean(), inplace=True)
  ```
- Categories:
  ```python
  df['job'].fillna('unknown', inplace=True)
  ```

2. Drop:
- Drop column:
  ```python
  df.drop('unnecessary_column', axis=1, inplace=True)
  ```
- Drop row:
  ```python
  df.dropna(inplace=True)
  ```

---

## 🔤 Standardize Inconsistent Text
```python
df['marital'] = df['marital'].str.lower()
df['marital'].replace({'single': 'single', 'SINGLE': 'single', 'Married': 'married'}, inplace=True)
```
Use
```python
df['column'].value_counts()
```
to detect inconsistencies.

---

## 🔢 Replace or Remove Non-Numeric Data
1. Label Encoding:
```python
from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()
df['y'] = le.fit_transform(df['y'])  # yes=1, no=0
```

2. One-hot Encoding:
```python
df = pd.get_dummies(df, columns=['job', 'marital'])
```

3. Drop if irrelevant:
```python
df.drop(['name'], axis=1, inplace=True)
```

---

## 🧹 Detect & Remove Noisy or Useless Columns
1. ID columns:
```python
df['id'].nunique() == len(df)
```
→ Probably not helpful.

2. No pattern with target → drop

---

## 🚫 Avoiding Data Leakage
Leakage = Using future or “cheating” info

Example:
1. Target: Did they subscribe?
2. Leak column: Subscription date

### ✅ Ask:
1. Would I know this info before the event happened?
2. Is this column created after the outcome?

If not → remove it.
❗ Data leakage is a critical mistake that gives your model unfair hints about the outcome.