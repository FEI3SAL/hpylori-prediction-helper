# H. pylori Prediction Helper

### AI for Software Engineering | SDG 3: Good Health and Well-being

## 1. Project Overview

The H. pylori Prediction Helper is a machine-learning educational prototype designed to demonstrate how artificial intelligence can analyse health-related data and classify simulated H. pylori outcomes.

The project uses Python, Pandas, Matplotlib, Scikit-learn, Random Forest and Gradio.

## 2. Problem Statement

H. pylori is a bacterial infection that affects the stomach and can contribute to gastritis and peptic ulcers.

This project demonstrates how machine learning can explore health-related variables and support health awareness.

## 3. Project Objectives

- Generate and analyse a simulated health dataset.
- Explore relationships between selected health variables.
- Train a Random Forest classification model.
- Evaluate machine-learning performance.
- Develop an interactive Gradio application.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Google Colab | Development environment |
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| Scikit-learn | Machine learning |
| Random Forest | Classification algorithm |
| Gradio | Interactive interface |

## 5. Dataset

The project uses 1,000 artificially generated records.

Features include:
- Age
- Gender
- Abdominal pain
- Nausea
- Bloating
- Family history
- Unsafe water
- Poor hygiene

Target variable:
- 1 = Simulated positive outcome
- 0 = Simulated negative outcome

## 6. Model Development

A Random Forest Classifier was trained using Scikit-learn.

The dataset was divided into:
- 80% training data.
- 20% testing data.

The model achieved 64% accuracy during the initial evaluation.

## 7. Application

Gradio provides an interactive interface where users can enter selected information and view the model's simulated classification output.

## 8. SDG Contribution

This project relates to Sustainable Development Goal 3: Good Health and Well-being.

It demonstrates how data analysis and artificial intelligence can contribute to health education and technology awareness.

## 9. Limitations

- The dataset is simulated, not collected from real patients.
- The model has not been clinically validated.
- The reported accuracy does not demonstrate real-world diagnostic performance.
- The application must not be used to diagnose H. pylori infection.

## 10. Future Improvements

- Obtain appropriately anonymised clinical data.
- Improve model evaluation.
- Explore additional machine-learning algorithms.
- Improve the application interface.
- Conduct proper external validation.

## 11. Author

AI for Software Engineering Project

## 12. Disclaimer

This project is an educational machine-learning demonstration. It is not a medical diagnostic tool and cannot replace professional medical testing.
