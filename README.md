# Practices Repository for the Knowledge and Reasoning (CRI) course

This repository contains the three practices developed for the CRI course.

**Authors:**
- Enric Ferrera Gonzalez
- Eduard José García Mendeleac
- Adrià Fernández Ortiz

---

## Practice 1: Solving Crosswords using Constraint Satisfaction Search

This practice focuses on solving constraint satisfaction problems (CSP) applied to the generation of crosswords. Two main algorithms were implemented to compare their efficiency:

- **`crossWord.py`**: Implements a simple **backtracking** algorithm. It assigns words to the crossword positions and backtracks when an assignment leads to a state with no solution.
- **`forwardCheckingCW.py`**: Implements a **forward checking** algorithm. This approach improves upon simple backtracking by "looking ahead" after each assignment. When a word is placed, it prunes the domains of neighboring variables (words), removing options that are no longer valid. This significantly reduces the search space.

### Execution
To run either of the scripts, a dictionary file and a crossword definition file are needed.

```bash
python crossWord.py
python forwardCheckingCW.py
```

---

## Practice 2: Implementation of Decision Trees (ID3)

In this practice, a decision tree-based classifier was built from scratch to predict whether a person's income exceeds $50K per year, using the "Adult" dataset from UCI.

The `Practica2_CRI_Final.ipynb` notebook documents the entire process:

1.  **Data Preprocessing**: Loading the dataset, handling null values (initially by deleting rows and later by imputing values with a predictive model), and discretization of continuous variables.
2.  **Model Implementation**: Creation of a `DecisionTreeID3` class that implements the ID3 algorithm, allowing the use of **Information Gain** or **Gini Index** as splitting criteria.
3.  **Training and Evaluation**: Training the model and evaluating it using metrics such as `accuracy` and `F1-score`, highlighting the importance of the latter for imbalanced datasets.
4.  **Optimization**: Searching for the best hyperparameters (`max_depth`, `criterion`) through **Grid Search** with cross-validation (K-Fold and Stratified K-Fold).
5.  **Visualization**: A function to visualize the resulting decision tree in a simplified way.

---

## Practice 3: Sentiment Classification with Naïve Bayes

This practice consists of implementing a **Naïve Bayes** classifier for sentiment analysis on a dataset of tweets.

The `Practica3_CRI.ipynb` notebook covers the following points:

1.  **Implementation from Scratch**: Building the Naïve Bayes algorithm, including:
    *   Creation of a dictionary of word frequencies for each class (positive/negative).
    *   Calculation of conditional probabilities P(word|class).
    *   Classification of new tweets using the logarithm of the probabilities to avoid underflow problems.
2.  **Laplace Smoothing**: Implementation of an improved version of the classifier that uses **Laplace (add-one) smoothing**. This technique is essential for handling words not seen during training and significantly improves the model's accuracy.
3.  **Experimental Analysis**: It evaluates how the model's accuracy is affected by:
    *   The **size of the training set**.
    *   The **size of the vocabulary** (number of unique words considered).

The results demonstrate the robustness of the classifier and the positive and necessary impact of Laplace smoothing on text classification problems.