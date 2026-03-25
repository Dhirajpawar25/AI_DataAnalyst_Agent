# Data Science & AI Engineer Intern Interview Preparation

## Complete Study Guide for Internship Applications

---

## 📚 Table of Contents

1. [Data Science Fundamentals](#data-science-fundamentals)
2. [Machine Learning Concepts](#machine-learning-concepts)
3. [Statistics & Probability](#statistics--probability)
4. [Python for Data Science](#python-for-data-science)
5. [Real-World Problems](#real-world-problems)
6. [Interview Questions](#interview-questions)
7. [Project Ideas](#project-ideas)
8. [Study Timeline](#study-timeline)

---

## Data Science Fundamentals

### What is Data Science?

**Definition**: Data science combines statistics, programming, and domain knowledge to extract insights from data and solve real-world problems.

**Data Science Pipeline**:
```
1. Problem Definition → 2. Data Collection → 3. Data Cleaning → 
4. EDA → 5. Feature Engineering → 6. Model Building → 
7. Evaluation → 8. Deployment → 9. Monitoring
```

### Key Roles in Data Science

| Role | Focus | Skills |
|------|-------|--------|
| **Data Analyst** | Descriptive analytics | SQL, Python, Visualization |
| **Data Scientist** | Predictive modeling | ML, Statistics, Programming |
| **ML Engineer** | Production ML systems | ML, Engineering, Ops |
| **AI Engineer** | Deep learning systems | DL, NLP/CV, Production |

### The Data Science Workflow

#### 1. **Problem Definition**
- Understand business objectives
- Define success metrics
- Identify constraints
- Estimate scope

**Example**: "Predict customer churn to reduce CLTV loss"
- Metric: Minimize false negatives (recall)
- Constraint: Model must run in <100ms
- Timeline: 2-3 weeks

#### 2. **Data Collection**
- Identify data sources
- Handle missing data
- Deal with imbalanced data
- Privacy/GDPR compliance

**Types of Data**:
- Structured: Databases, CSVs (rows & columns)
- Unstructured: Images, text, audio, video
- Semi-structured: JSON, XML

#### 3. **Exploratory Data Analysis (EDA)**

**Goal**: Understand data patterns, distributions, relationships

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('data.csv')

# Basic info
print(df.head())           # First 5 rows
print(df.info())           # Data types, missing values
print(df.describe())       # Statistical summary

# Missing values
print(df.isnull().sum())
print(df.isnull().sum() / len(df) * 100)  # % missing

# Data types
print(df.dtypes)

# Value counts (categorical)
print(df['category'].value_counts())

# Correlations
print(df.corr())

# Visualizations
df.hist(bins=30, figsize=(12, 8))
sns.heatmap(df.corr(), annot=True)
```

**Key EDA Questions**:
- What are the data types?
- Are there missing values? How much?
- What's the distribution of each variable?
- Are there outliers?
- What are the relationships between variables?
- Is data imbalanced (class distribution)?

#### 4. **Data Cleaning**

**Common Issues & Solutions**:

```python
# 1. Missing Values
# Strategy 1: Drop rows
df_clean = df.dropna()

# Strategy 2: Fill with mean (numerical)
df['age'] = df['age'].fillna(df['age'].mean())

# Strategy 3: Fill with mode (categorical)
df['city'] = df['city'].fillna(df['city'].mode()[0])

# Strategy 4: Forward fill (time series)
df['value'] = df['value'].fillna(method='ffill')

# 2. Duplicates
df_clean = df.drop_duplicates()

# 3. Outliers (z-score method)
from scipy import stats
z_scores = np.abs(stats.zscore(df['amount']))
df_clean = df[z_scores < 3]

# 4. Data type conversion
df['date'] = pd.to_datetime(df['date'])
df['category'] = df['category'].astype('category')

# 5. String cleaning
df['text'] = df['text'].str.lower()
df['text'] = df['text'].str.replace('[^a-z0-9s]', '')
```

#### 5. **Feature Engineering**

**Definition**: Creating new features from raw data to improve model performance

```python
# Numerical Features
df['age_squared'] = df['age'] ** 2
df['age_log'] = np.log(df['age'] + 1)
df['budget_per_user'] = df['total_budget'] / df['num_users']

# Categorical Features (One-Hot Encoding)
df_encoded = pd.get_dummies(df, columns=['category'])

# Categorical Features (Label Encoding)
from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()
df['category_encoded'] = le.fit_transform(df['category'])

# Date Features
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['day_of_week'] = df['date'].dt.dayofweek
df['is_weekend'] = df['date'].dt.dayofweek.isin([5, 6])

# Polynomial Features
from sklearn.preprocessing import PolynomialFeatures
poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)

# Feature Scaling
from sklearn.preprocessing import StandardScaler, MinMaxScaler
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
```

**Why Feature Engineering?**
- Raw features may not be predictive
- Helps the model learn patterns
- Can capture domain knowledge
- Often more impactful than model choice

#### 6. **Feature Selection**

```python
# 1. Correlation with target
correlations = df.corr()['target'].sort_values()

# 2. Drop low variance features
from sklearn.feature_selection import VarianceThreshold
selector = VarianceThreshold(threshold=0.01)
X_selected = selector.fit_transform(X)

# 3. Feature importance from tree model
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier()
rf.fit(X, y)
importances = rf.feature_importances_

# 4. Recursive Feature Elimination
from sklearn.feature_selection import RFE
rfe = RFE(estimator=LogisticRegression(), n_features_to_select=10)
X_selected = rfe.fit_transform(X, y)
```

---

## Machine Learning Concepts

### Types of Machine Learning

#### 1. **Supervised Learning** (labeled data)

```
Training data: (X, y) where X = features, y = target
Goal: Learn mapping from X → y
```

**Classification** (predicting categories):
```
Examples:
- Email spam detection (spam/not spam)
- Disease diagnosis (disease/healthy)
- Customer churn (will churn/won't churn)
- Image classification (dog/cat/bird)
```

**Regression** (predicting continuous values):
```
Examples:
- House price prediction
- Stock price forecasting
- Temperature prediction
- Sales forecasting
```

#### 2. **Unsupervised Learning** (unlabeled data)

**Clustering** (grouping similar items):
```python
from sklearn.cluster import KMeans

# K-Means Clustering
kmeans = KMeans(n_clusters=3)
labels = kmeans.fit_predict(X)

# Customer segmentation example
# Find 3 customer segments based on spending patterns
```

**Dimensionality Reduction** (reducing features):
```python
from sklearn.decomposition import PCA

# Principal Component Analysis
pca = PCA(n_components=2)
X_reduced = pca.fit_transform(X)

# Useful for visualization and faster training
```

#### 3. **Reinforcement Learning** (learning from rewards)

```
Agent takes actions → Environment gives reward/penalty
Goal: Maximize cumulative reward

Examples:
- Game playing (Chess, Go, video games)
- Robotics control
- Autonomous driving
- Recommendation systems
```

### Common Algorithms

#### **Classification Algorithms**

**1. Logistic Regression** (Linear)
```python
from sklearn.linear_model import LogisticRegression

# Simple, interpretable, good baseline
model = LogisticRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)

# Probability predictions
probabilities = model.predict_proba(X_test)

# Why use?
# - Fast and interpretable
# - Probabilistic (gives confidence scores)
# - Good for binary classification
```

**2. Decision Trees**
```python
from sklearn.tree import DecisionTreeClassifier

# Create splits on features recursively
model = DecisionTreeClassifier(max_depth=5)
model.fit(X_train, y_train)

# Advantage: Interpretable (can visualize)
# Disadvantage: Prone to overfitting
```

**3. Random Forest** (Ensemble of trees)
```python
from sklearn.ensemble import RandomForestClassifier

# Many trees voting on the prediction
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# Better generalization than single tree
# Can handle non-linear relationships
```

**4. Support Vector Machine (SVM)**
```python
from sklearn.svm import SVC

# Finds optimal hyperplane separating classes
model = SVC(kernel='rbf')  # Linear, rbf, poly kernels
model.fit(X_train, y_train)

# Good for binary classification
# Works well with small-medium datasets
```

**5. Neural Networks**
```python
from sklearn.neural_network import MLPClassifier

# Multiple layers of neurons
model = MLPClassifier(hidden_layer_sizes=(100, 50))
model.fit(X_train, y_train)

# Can learn complex non-linear patterns
# Requires more data and computation
```

#### **Regression Algorithms**

**1. Linear Regression**
```python
from sklearn.linear_model import LinearRegression

# Fits a line (or hyperplane in multi-dim)
model = LinearRegression()
model.fit(X_train, y_train)

# Simple, interpretable
# Best when relationship is linear
```

**2. Decision Tree Regression**
```python
from sklearn.tree import DecisionTreeRegressor

model = DecisionTreeRegressor(max_depth=5)
model.fit(X_train, y_train)
```

**3. Random Forest Regression**
```python
from sklearn.ensemble import RandomForestRegressor

model = RandomForestRegressor(n_estimators=100)
model.fit(X_train, y_train)
```

**4. Gradient Boosting**
```python
from sklearn.ensemble import GradientBoostingRegressor

# Trees added sequentially, each correcting previous errors
model = GradientBoostingRegressor()
model.fit(X_train, y_train)

# Often best performer in competitions
```

### Model Training Pipeline

```python
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score

# 1. Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 2. Create model
model = RandomForestClassifier()

# 3. Train model
model.fit(X_train, y_train)

# 4. Make predictions
y_pred = model.predict(X_test)

# 5. Evaluate
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)

print(f"Accuracy: {accuracy:.3f}")
print(f"Precision: {precision:.3f}")
print(f"Recall: {recall:.3f}")
```

### Hyperparameter Tuning

```python
from sklearn.model_selection import GridSearchCV

# Define parameter grid
param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [5, 10, 15, None],
    'min_samples_split': [2, 5, 10]
}

# Grid search with cross-validation
grid_search = GridSearchCV(
    RandomForestClassifier(),
    param_grid,
    cv=5  # 5-fold cross-validation
)

grid_search.fit(X_train, y_train)

# Best parameters
print(grid_search.best_params_)
print(grid_search.best_score_)

# Use best model
best_model = grid_search.best_estimator_
```

### Evaluation Metrics

#### **Classification Metrics**

```
Confusion Matrix:
                Predicted
                Positive  Negative
Actual Positive    TP       FN
       Negative    FP       TN
```

**1. Accuracy** - How many correct predictions?
```
Accuracy = (TP + TN) / (TP + TN + FP + FN)
Best for: Balanced datasets
```

**2. Precision** - Of positive predictions, how many correct?
```
Precision = TP / (TP + FP)
Best for: When false positives are costly (spam detection)
```

**3. Recall** - Of actual positives, how many detected?
```
Recall = TP / (TP + FN)
Best for: When false negatives are costly (disease diagnosis)
```

**4. F1-Score** - Harmonic mean of precision and recall
```
F1 = 2 * (Precision * Recall) / (Precision + Recall)
Best for: Imbalanced datasets
```

**5. ROC-AUC** - Area under Receiver Operating Characteristic curve
```
AUC = 1.0 → Perfect classifier
AUC = 0.5 → Random classifier
Best for: Evaluating probability predictions
```

```python
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, 
    f1_score, roc_auc_score, confusion_matrix, 
    classification_report
)

# Get all metrics at once
print(classification_report(y_test, y_pred))

# ROC-AUC (needs probabilities)
y_pred_proba = model.predict_proba(X_test)[:, 1]
auc = roc_auc_score(y_test, y_pred_proba)
```

#### **Regression Metrics**

```python
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

# 1. Mean Absolute Error (MAE)
mae = mean_absolute_error(y_test, y_pred)

# 2. Mean Squared Error (MSE)
mse = mean_squared_error(y_test, y_pred)

# 3. Root Mean Squared Error (RMSE)
rmse = np.sqrt(mse)

# 4. R² Score (how much variance explained)
r2 = r2_score(y_test, y_pred)
# R² = 1 → Perfect fit
# R² = 0 → Model as good as mean baseline
```

### Overfitting vs Underfitting

```
Underfitting: High bias, low variance
- Model too simple
- High training error, high test error
- Solution: Use complex model, more features, less regularization

Optimal Fitting: Low bias, reasonable variance
- Model complexity matches problem
- Low training error, low test error

Overfitting: Low bias, high variance
- Model too complex
- Low training error, high test error
- Solution: Use simpler model, regularization, more data
```

**Preventing Overfitting**:
```python
# 1. Regularization (penalize complex models)
# L1 (Lasso): feature selection
# L2 (Ridge): feature shrinkage

from sklearn.linear_model import Ridge, Lasso

ridge_model = Ridge(alpha=1.0)  # Higher alpha = more regularization
lasso_model = Lasso(alpha=0.1)

# 2. Early stopping (in neural networks)
# Stop training when validation loss increases

# 3. Cross-validation (evaluate on multiple folds)
from sklearn.model_selection import cross_val_score

scores = cross_val_score(model, X_train, y_train, cv=5)
print(f"Cross-validation scores: {scores}")
print(f"Mean CV score: {scores.mean():.3f}")

# 4. Dropout (in neural networks, randomly disable neurons)

# 5. Data augmentation (create synthetic training data)
```

---

## Statistics & Probability

### Probability Basics

**Definitions**:
```
P(A) = Probability of event A
P(A|B) = Conditional probability (A given B happened)
P(A AND B) = Joint probability
```

**Basic Rules**:
```
1. P(A) ∈ [0, 1]

2. P(A) + P(not A) = 1

3. P(A OR B) = P(A) + P(B) - P(A AND B)

4. P(A|B) = P(A AND B) / P(B)  [Conditional Probability]

5. Bayes' Theorem:
   P(A|B) = P(B|A) * P(A) / P(B)
```

### Bayes' Theorem Application

**Example: Disease Diagnosis**
```
- 1% of population has disease
- Test accuracy: 99% (true positive rate)
- Test false positive rate: 5%

Question: If test is positive, what's probability patient has disease?

P(Disease|Positive) = P(Positive|Disease) * P(Disease) / P(Positive)

P(Disease) = 0.01
P(Positive|Disease) = 0.99
P(Positive|No Disease) = 0.05

P(Positive) = P(Positive|Disease)*P(Disease) + P(Positive|No Disease)*P(No Disease)
            = 0.99*0.01 + 0.05*0.99
            = 0.0099 + 0.0495
            = 0.0594

P(Disease|Positive) = 0.99 * 0.01 / 0.0594 ≈ 0.167

So even with positive test, only 16.7% chance of having disease!
(Because disease is rare)
```

### Distributions

#### **Normal Distribution (Gaussian)**
```
- Bell-shaped, symmetric
- Defined by mean (μ) and standard deviation (σ)
- 68% of data within 1σ of mean
- 95% within 2σ
- 99.7% within 3σ

Many natural phenomena follow normal distribution:
- Heights, weights, test scores, etc.
```

#### **Binomial Distribution**
```
- Number of successes in n independent trials
- Each trial has probability p of success

Example: Flipping coin 10 times, how many heads?
- n = 10
- p = 0.5
- Possible outcomes: 0 to 10 heads
```

#### **Poisson Distribution**
```
- Number of events in fixed time/space interval
- Defined by parameter λ (average rate)

Example: Number of emails received per hour
- λ = 5 (average 5 emails/hour)
- Can get 0, 1, 2, ... emails in any hour
```

### Hypothesis Testing

**Goal**: Determine if observed difference is real or due to chance

```
1. Null Hypothesis (H₀): No effect/difference
2. Alternative Hypothesis (H₁): There is an effect/difference
3. Test statistic: Computed from data
4. P-value: Probability of observing this result if H₀ is true
5. Significance level (α): Usually 0.05

If p-value < α: Reject H₀ (result is significant)
If p-value ≥ α: Fail to reject H₀
```

**Example: A/B Testing**
```
Control: 1000 users, 100 conversions (10%)
Test: 1000 users, 120 conversions (12%)

Is 2% difference statistically significant?

Null Hypothesis: Both versions have same conversion rate
Alternative: Test version has different rate

Run chi-square test:
- If p-value < 0.05: Significant difference
- If p-value ≥ 0.05: Not significant (could be due to chance)
```

### Correlation vs Causation

```
Correlation: Two variables move together
Causation: One variable causes change in other

⚠️ Critical: Correlation ≠ Causation

Examples of spurious correlation:
- Ice cream sales ↑ & drowning deaths ↑
  (Both increase in summer)
- Nicolas Cage films released & pool drowning deaths
  (Just coincidence)

To establish causation:
1. Randomized controlled experiments
2. Strong logical mechanism
3. Rule out confounding variables
4. Dose-response relationship
5. Temporal ordering (cause before effect)
```

### Common Statistical Mistakes

**1. P-hacking / Multiple Testing**
```
If you run 20 tests with α=0.05:
Expected false positives: 20 * 0.05 = 1

Solution: Bonferroni correction
New α = 0.05 / 20 = 0.0025
```

**2. Sample Size**
```
Small sample = unreliable results
Large sample = even small effects become significant

Always check: "Is the effect size large enough to matter?"
```

**3. Survivor Bias**
```
Example: Analyzing businesses that survived 10 years
Missing: All failed businesses

This makes survivors look more successful than average
```

---

## Python for Data Science

### Essential Libraries

#### **NumPy** (Numerical computing)
```python
import numpy as np

# Arrays (faster than lists)
arr = np.array([1, 2, 3, 4, 5])
matrix = np.array([[1, 2], [3, 4]])

# Creating arrays
zeros = np.zeros((3, 3))
ones = np.ones((2, 5))
range_arr = np.arange(0, 10, 2)  # 0 to 10, step 2
linspace_arr = np.linspace(0, 1, 5)  # 5 evenly spaced values

# Operations
arr + 1  # Element-wise addition
arr * 2  # Element-wise multiplication
arr ** 2  # Element-wise power

# Linear algebra
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
np.dot(A, B)  # Matrix multiplication

# Statistics
np.mean(arr)
np.std(arr)
np.median(arr)
np.percentile(arr, 75)

# Reshaping
arr.reshape(5, 1)  # Reshape to 5x1 matrix

# Indexing and slicing
arr[0]      # First element
arr[1:3]    # Elements 1 and 2
arr[-1]     # Last element
```

#### **Pandas** (Data manipulation)
```python
import pandas as pd

# Loading data
df = pd.read_csv('data.csv')
df = pd.read_excel('data.xlsx')
df = pd.read_sql(query, connection)

# DataFrame structure
df.head()           # First 5 rows
df.tail()           # Last 5 rows
df.shape            # (rows, columns)
df.info()           # Data types, non-null counts
df.describe()       # Statistical summary

# Selecting data
df['column_name']   # Single column (Series)
df[['col1', 'col2']]  # Multiple columns (DataFrame)
df.iloc[0]          # First row by position
df.loc[df['age'] > 25]  # Rows where age > 25

# Filtering
df[df['city'] == 'New York']
df[(df['age'] > 20) & (df['salary'] > 50000)]

# Creating new columns
df['age_group'] = pd.cut(df['age'], bins=[0, 20, 40, 60, 100])
df['log_salary'] = np.log(df['salary'])

# Grouping and aggregation
df.groupby('city')['salary'].mean()
df.groupby('department').agg({'salary': 'mean', 'age': 'std'})

# Sorting
df.sort_values('salary', ascending=False)

# Merging
merged = pd.merge(df1, df2, on='key')

# Pivot tables
pivot = df.pivot_table(values='salary', index='department', aggfunc='mean')
```

#### **Scikit-learn** (Machine learning)
```python
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train_scaled, y_train)

# Predictions
y_pred = model.predict(X_test_scaled)

# Evaluation
accuracy = accuracy_score(y_test, y_pred)
```

#### **Matplotlib & Seaborn** (Visualization)
```python
import matplotlib.pyplot as plt
import seaborn as sns

# Line plot
plt.plot(x, y)
plt.xlabel('X axis')
plt.ylabel('Y axis')
plt.title('My Plot')
plt.show()

# Histogram
plt.hist(data, bins=30)

# Scatter plot
plt.scatter(x, y)

# Seaborn (built on matplotlib, better aesthetics)
sns.set_style("darkgrid")

# Box plot
sns.boxplot(data=df, x='category', y='value')

# Heatmap
sns.heatmap(correlation_matrix, annot=True)

# Distribution plot
sns.distplot(data)

# Multiple subplots
fig, axes = plt.subplots(2, 2)
axes[0, 0].plot(x1, y1)
axes[0, 1].plot(x2, y2)
```

---

## Real-World Problems

### Problem 1: Customer Churn Prediction

**Problem**: Predict which customers will leave

**Solution Steps**:
```
1. Data Collection: Customer data (usage, payment, demographics)
2. EDA: Analyze churn rate, features correlated with churn
3. Feature Engineering: 
   - Customer lifetime value
   - Usage trends
   - Payment frequency
4. Model: Classification (Logistic Regression, Random Forest)
5. Evaluation: Focus on recall (catch likely churners)
6. Business Action: Target high-risk customers with retention offers
```

**Key Metrics**:
```
- Recall: Don't miss churners
- ROI: Cost of prevention < Cost of acquiring new customer
```

### Problem 2: Recommendation System

**Problem**: Recommend products to users

**Approaches**:

```
1. Collaborative Filtering
   - User A likes movies 1,2,3
   - User B likes movies 1,2,4
   - → Recommend movie 4 to User A
   
2. Content-Based
   - User likes action movies
   - → Recommend new action movies
   
3. Hybrid
   - Combine collaborative + content-based
```

**Implementation**:
```python
from sklearn.metrics.pairwise import cosine_similarity

# User-Item matrix
# Rows: Users, Columns: Items, Values: Ratings
user_item_matrix = [[5, 3, 0, 0],  # User 1
                    [4, 0, 3, 0],  # User 2
                    [0, 4, 4, 5]]  # User 3

# Find similar users
similarity = cosine_similarity(user_item_matrix)

# Recommend items liked by similar users
```

### Problem 3: Fraud Detection

**Problem**: Detect fraudulent transactions

**Challenges**:
```
- Imbalanced data (fraud is rare)
- False positives hurt user experience
- Real-time predictions needed
```

**Solution**:
```python
# Handle imbalanced data
from imblearn.over_sampling import SMOTE

smote = SMOTE()
X_resampled, y_resampled = smote.fit_resample(X_train, y_train)

# Use appropriate metrics
# Focus on precision to minimize false positives
# Or use threshold tuning
from sklearn.metrics import precision_recall_curve

precision, recall, thresholds = precision_recall_curve(y_test, y_pred_proba)

# Find threshold that balances precision-recall
optimal_threshold = thresholds[np.argmax(precision + recall)]
```

### Problem 4: Sentiment Analysis

**Problem**: Analyze sentiment of text (positive, negative, neutral)

**Solution**:
```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.naive_bayes import MultinomialNB

# TF-IDF: Convert text to numbers
vectorizer = TfidfVectorizer(max_features=5000)
X = vectorizer.fit_transform(texts)

# Simple model
model = MultinomialNB()
model.fit(X_train, y_train)

# Or use pre-trained models
from transformers import pipeline

sentiment_pipeline = pipeline("sentiment-analysis")
result = sentiment_pipeline("This movie is great!")
```

---

## Interview Questions

### Conceptual Questions

#### **Q1: What's the difference between validation and test set?**
```
Training Set (60%):
- Used to train the model
- Model sees these examples

Validation Set (20%):
- Used to tune hyperparameters
- Evaluate during training
- Model doesn't see labels during training but we use them for evaluation

Test Set (20%):
- Final evaluation
- Model hasn't seen these examples
- Simulates real-world performance

Why separate validation and test?
- Validation set: Tune model based on this
- If use same for testing, overfitting to test set
- Test set: True measure of generalization

Common mistake:
- Tuning hyperparameters on test set
- Then your test performance is artificially high
```

#### **Q2: How do you handle imbalanced data?**
```
Problem: One class much more common than other
Example: 99% negative, 1% positive

Solutions:

1. Resampling
   - Oversampling: Duplicate minority class (can overfit)
   - Undersampling: Remove majority class (lose data)
   - Balanced: Combine both
   
2. SMOTE (Synthetic Minority Oversampling)
   - Create synthetic samples of minority class
   - Prevents overfitting unlike simple duplication
   
3. Class weights
   - More penalty for misclassifying minority class
   
4. Metrics
   - Don't use accuracy (model can be 99% accurate by predicting all negative)
   - Use: Precision, Recall, F1-Score, ROC-AUC

5. Threshold tuning
   - Default threshold is 0.5
   - Adjust based on business needs
```

#### **Q3: What's regularization and why use it?**
```
Problem: Model overfits (learns training data perfectly)
- High training accuracy, low test accuracy

Solution: Regularization (penalize complexity)

1. L1 (Lasso): λ * Σ|weights|
   - Shrinks some weights to zero
   - Feature selection
   
2. L2 (Ridge): λ * Σ(weights²)
   - Shrinks all weights proportionally
   - Better for correlated features
   
3. Dropout (Neural Networks)
   - Randomly disable neurons during training
   - Prevents co-adaptation
   
4. Early Stopping
   - Monitor validation loss
   - Stop when validation loss increases
   
5. Data Augmentation
   - Create synthetic training data

Higher regularization:
- More underfitting (simpler model)
- Lower variance, higher bias
- Better generalization

Lower regularization:
- More overfitting (complex model)
- Lower bias, higher variance
- Better training performance
```

#### **Q4: What's the bias-variance tradeoff?**
```
Bias: Error from overly simple assumptions
- Underfitting
- Model can't capture patterns
- High training error, high test error

Variance: Model's sensitivity to new data
- Overfitting
- Model too specific to training data
- Low training error, high test error

Goal: Balance between bias and variance

Total Error = Bias² + Variance + Irreducible Error

Ways to reduce bias:
- More complex model
- More features
- Less regularization

Ways to reduce variance:
- Simpler model
- Less features (feature selection)
- More training data
- More regularization
- Ensemble methods

Bias-Variance in different contexts:
- Linear Regression: High Bias, Low Variance
- Neural Networks: Low Bias, High Variance
- Random Forest: Low Bias, Low-Medium Variance
```

#### **Q5: How do you evaluate a regression model?**
```
1. Mean Absolute Error (MAE)
   - Average absolute difference
   - Same units as target
   - Best: 0, Worse: Unbounded
   
2. Mean Squared Error (MSE)
   - Average squared difference
   - Penalizes large errors more
   - Sensitive to outliers
   
3. Root Mean Squared Error (RMSE)
   - Square root of MSE
   - Interpretable (same units as target)
   
4. R² (Coefficient of Determination)
   - How much variance explained (0 to 1)
   - R² = 1: Perfect fit
   - R² = 0: No better than mean baseline
   - Adjusted R²: Penalizes adding features
   
5. Mean Absolute Percentage Error (MAPE)
   - MAE as percentage of actual values
   - Good for comparing across different scales

Which to use?
- MAE: General purpose
- RMSE: When outliers important
- R²: Compare models, interpretability
- MAPE: Time series with different scales
```

#### **Q6: Explain cross-validation**
```
Goal: Better estimate of model performance

Standard train-test split:
- One random split can be unlucky
- High variance in performance estimate

K-Fold Cross-validation:
1. Split data into k folds (typically 5 or 10)
2. For each fold:
   - Use fold as test set
   - Use other k-1 folds as training set
   - Train model and evaluate
3. Average all k scores

Advantages:
- Use all data for training and testing
- More stable performance estimate
- Better for small datasets

Types:
- K-Fold: Random splits
- Stratified K-Fold: Maintain class distribution
- Time Series Split: For temporal data
- Leave-One-Out: k = n (computationally expensive)

Example:
```python
from sklearn.model_selection import cross_val_score

scores = cross_val_score(model, X, y, cv=5)
print(f"Scores: {scores}")
print(f"Mean: {scores.mean():.3f}, Std: {scores.std():.3f}")
# If std is high, model is unstable
```

#### **Q7: What's an ensemble method?**
```
Idea: Combine multiple models for better predictions

Bagging (Bootstrap Aggregating):
- Train multiple models on different subsets
- Each model votes on prediction
- Example: Random Forest
- Reduces variance (overfitting)

Boosting:
- Train models sequentially
- Each model corrects errors of previous
- Example: Gradient Boosting, XGBoost
- Reduces bias (underfitting)

Stacking:
- Train multiple models
- Use their predictions as input to meta-model
- Can combine strengths of different algorithms

Why ensemble works:
- If models make different errors, averaging reduces error
- Diversity is key
```

#### **Q8: How do you handle missing data?**
```
Amount of missing data:
- < 5%: Can usually ignore or handle simply
- 5-20%: Need thoughtful approach
- > 20%: Major problem, may need feature engineering

Strategies:

1. Delete rows (if few missing values)
   - Simple but lose data
   
2. Delete columns (if feature has too many missing)
   - Simple but lose information
   
3. Imputation:
   - Fill with mean (numerical): Don't use info from test set!
   - Fill with mode (categorical)
   - Forward fill (time series)
   - Linear interpolation (time series)
   
4. Model-based:
   - Use other features to predict missing values
   - K-NN imputation
   - Multiple imputation
   
5. Create indicator variable
   - Sometimes missingness is informative
   - Create binary "was_missing" feature
   
Best practices:
- Impute using only training data statistics
- Apply same transformation to test data
- Document your approach
```

#### **Q9: What's feature importance?**
```
Definition: How much does each feature contribute to predictions?

Why important:
- Understand model
- Feature selection
- Business insights

Methods:

1. Tree-based models:
```python
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier()
model.fit(X, y)
importances = model.feature_importances_
# How much did each split on this feature reduce error?

2. Permutation importance:
```python
from sklearn.inspection import permutation_importance

importance = permutation_importance(model, X_test, y_test)
# Shuffle each feature, how much does performance drop?

3. SHAP values (more complex):
```python
import shap

explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X_test)
# How much does each feature contribute to each prediction?
```

#### **Q10: How do you choose between models?**
```
Factors to consider:

1. Performance
   - Accuracy, F1-score, AUC, etc.
   - Use cross-validation for reliable estimate
   
2. Interpretability
   - Linear models: Easy to explain
   - Trees: Can visualize
   - Neural networks: Black box
   - Important for regulated industries
   
3. Complexity
   - Simple models faster to train
   - Less hyperparameter tuning
   - Easier to debug
   
4. Data requirements
   - Linear models: Work with small data
   - Neural networks: Need lots of data
   - Tree-based: Good with medium data
   
5. Runtime
   - Linear model: Fast prediction
   - Neural network: Slower prediction
   - Some problems need <100ms response
   
6. Explainability required?
   - Yes: Logistic regression, decision tree
   - No: Neural network, ensemble can be more accurate

General approach:
1. Start simple (linear regression, logistic regression)
2. Baseline to compare against
3. Try tree-based (random forest)
4. Try neural networks if needed
5. Ensemble multiple models
6. Regular updates to prevent concept drift
```

### Coding Questions

#### **Q11: Implement train-test split**
```python
def train_test_split_manual(X, y, test_size=0.2, random_state=42):
    """Split data into train and test sets"""
    np.random.seed(random_state)
    
    n_samples = len(X)
    indices = np.random.permutation(n_samples)
    
    split_point = int(n_samples * (1 - test_size))
    
    train_indices = indices[:split_point]
    test_indices = indices[split_point:]
    
    X_train = X[train_indices]
    X_test = X[test_indices]
    y_train = y[train_indices]
    y_test = y[test_indices]
    
    return X_train, X_test, y_train, y_test

# Usage
X_train, X_test, y_train, y_test = train_test_split_manual(X, y, test_size=0.2)
```

#### **Q12: Implement confusion matrix**
```python
def confusion_matrix_manual(y_true, y_pred):
    """Calculate confusion matrix"""
    tp = np.sum((y_true == 1) & (y_pred == 1))
    tn = np.sum((y_true == 0) & (y_pred == 0))
    fp = np.sum((y_true == 0) & (y_pred == 1))
    fn = np.sum((y_true == 1) & (y_pred == 0))
    
    return np.array([[tn, fp],
                     [fn, tp]])

# Calculate metrics
def classification_metrics(y_true, y_pred):
    cm = confusion_matrix_manual(y_true, y_pred)
    tn, fp, fn, tp = cm.flatten()
    
    accuracy = (tp + tn) / (tp + tn + fp + fn)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1': f1
    }
```

#### **Q13: Implement KNN classifier**
```python
class KNNClassifier:
    def __init__(self, k=3):
        self.k = k
        self.X_train = None
        self.y_train = None
    
    def fit(self, X_train, y_train):
        """Store training data"""
        self.X_train = X_train
        self.y_train = y_train
    
    def predict(self, X_test):
        """Predict class for each sample"""
        predictions = []
        for sample in X_test:
            # Calculate distances to all training samples
            distances = np.sqrt(np.sum((self.X_train - sample) ** 2, axis=1))
            
            # Find k nearest neighbors
            k_indices = np.argsort(distances)[:self.k]
            k_labels = self.y_train[k_indices]
            
            # Majority vote
            prediction = np.bincount(k_labels).argmax()
            predictions.append(prediction)
        
        return np.array(predictions)

# Usage
knn = KNNClassifier(k=3)
knn.fit(X_train, y_train)
y_pred = knn.predict(X_test)
```

#### **Q14: Implement decision tree split**
```python
def entropy(y):
    """Calculate entropy of labels"""
    classes, counts = np.unique(y, return_counts=True)
    probabilities = counts / len(y)
    return -np.sum(probabilities * np.log2(probabilities + 1e-10))

def information_gain(y_parent, y_left, y_right):
    """Calculate information gain of a split"""
    n_left = len(y_left)
    n_right = len(y_right)
    n_total = n_left + n_right
    
    parent_entropy = entropy(y_parent)
    left_entropy = entropy(y_left)
    right_entropy = entropy(y_right)
    
    weighted_child_entropy = (n_left/n_total * left_entropy + 
                              n_right/n_total * right_entropy)
    
    return parent_entropy - weighted_child_entropy

def find_best_split(X, y):
    """Find best feature and threshold to split on"""
    best_gain = 0
    best_feature = 0
    best_threshold = 0
    
    for feature_idx in range(X.shape[1]):
        thresholds = np.unique(X[:, feature_idx])
        
        for threshold in thresholds:
            left_mask = X[:, feature_idx] <= threshold
            right_mask = ~left_mask
            
            if len(y[left_mask]) == 0 or len(y[right_mask]) == 0:
                continue
            
            gain = information_gain(y, y[left_mask], y[right_mask])
            
            if gain > best_gain:
                best_gain = gain
                best_feature = feature_idx
                best_threshold = threshold
    
    return best_feature, best_threshold, best_gain
```

---

## Project Ideas

### Beginner Projects

1. **Iris Flower Classification**
   - Dataset: Famous 150 samples of iris flowers
   - Task: Classify into 3 species
   - Skills: Data loading, train-test split, basic ML model
   - Time: 2-3 hours

2. **Housing Price Prediction**
   - Dataset: Boston housing or similar
   - Task: Predict house prices from features
   - Skills: Regression, feature scaling, evaluation
   - Time: 3-4 hours

3. **Movie Recommendation**
   - Dataset: Movie ratings
   - Task: Recommend movies to users
   - Skills: Matrix factorization, similarity metrics
   - Time: 4-5 hours

### Intermediate Projects

4. **Customer Churn Prediction**
   - Dataset: Telecom/banking customer data
   - Task: Predict which customers will leave
   - Skills: Imbalanced data, feature engineering, evaluation metrics
   - Time: 8-10 hours

5. **Sentiment Analysis**
   - Dataset: Twitter/movie reviews
   - Task: Classify as positive/negative/neutral
   - Skills: NLP, text preprocessing, text vectorization
   - Time: 10-12 hours

6. **Stock Price Prediction**
   - Dataset: Historical stock data
   - Task: Predict future prices
   - Skills: Time series analysis, ARIMA/LSTM
   - Time: 12-15 hours

### Advanced Projects

7. **Face Recognition**
   - Dataset: Face images
   - Task: Identify/recognize faces
   - Skills: Deep learning, CNNs, computer vision
   - Time: 20+ hours

8. **Chatbot**
   - Task: Build conversational AI
   - Skills: NLP, transformers, sequence-to-sequence
   - Time: 30+ hours

---

## Study Timeline

### Week 1-2: Foundations
- [ ] Python basics (lists, dicts, loops, functions)
- [ ] NumPy arrays and operations
- [ ] Pandas DataFrames and basic operations
- [ ] Basic statistics (mean, std, distribution)

### Week 3-4: Data Science Fundamentals
- [ ] Exploratory Data Analysis (EDA)
- [ ] Data cleaning and preprocessing
- [ ] Feature engineering basics
- [ ] Train-test split concept

### Week 5-6: Machine Learning
- [ ] Supervised vs Unsupervised learning
- [ ] Classification algorithms
- [ ] Regression algorithms
- [ ] Model evaluation metrics

### Week 7-8: Advanced Concepts
- [ ] Hyperparameter tuning
- [ ] Cross-validation
- [ ] Ensemble methods
- [ ] Overfitting and regularization

### Week 9-10: Specialized Topics
- [ ] Deep learning (optional)
- [ ] NLP (optional)
- [ ] Computer vision (optional)
- [ ] Time series (optional)

### Week 11-12: Projects and Practice
- [ ] Build 1-2 complete projects
- [ ] Practice interview questions
- [ ] Code implementation challenges
- [ ] Review concepts weekly

---

## Interview Tips

### Before the Interview
1. **Practice coding**: Use LeetCode, HackerRank (easy/medium level)
2. **Do projects**: Build 2-3 complete ML projects
3. **Know your projects**: Be ready to explain in detail
4. **Review statistics**: Be comfortable with probability and distributions
5. **Prepare questions**: Ask about team, role, challenges

### During the Interview
1. **Think out loud**: Explain your reasoning
2. **Ask clarifying questions**: Don't assume unknowns
3. **Start simple**: Begin with baseline model, improve iteratively
4. **Consider trade-offs**: Time vs accuracy, interpretability vs performance
5. **Test your code**: Trace through examples

### Common Interview Formats
1. **Technical assessment**: Coding problem (30-60 min)
2. **Take-home project**: Build ML model (1-3 days)
3. **System design**: Design data pipeline (45-60 min)
4. **Behavioral**: Why interested, challenges you've faced
5. **Case study**: Given real dataset, propose solution

---

## Resources to Study

### Online Courses
- Coursera: Machine Learning by Andrew Ng (free audit)
- Fast.ai: Practical Deep Learning for Coders
- DataCamp: Python for Data Science
- Kaggle Learn: Free micro-courses

### Books
- "Hands-On Machine Learning" by Aurélien Géron
- "Introduction to Statistical Learning" (free online)
- "Deep Learning" by Goodfellow, Bengio, Courville

### Websites
- Kaggle.com: Datasets and competitions
- Papers With Code: Latest research and implementations
- Towards Data Science: Medium blog posts
- KDnuggets: News and tutorials

### YouTube Channels
- StatQuest with Josh Starmer (statistics)
- 3Blue1Brown (visualizing math concepts)
- Sentdex (Python and ML tutorials)

---

**Good luck with your interviews! 🚀**

Focus on understanding concepts deeply, practicing code, and building projects. Companies value practical experience over memorization.
