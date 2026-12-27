import pandas as pd
import gradio as gr

from sklearn.ensemble import RandomForestClassifier

# Load simulated dataset
df = pd.read_csv("h_pylori_dataset.csv")

# Prepare features
df["Gender"] = df["Gender"].map({
    "Male": 1,
    "Female": 0
})

X = df.drop("H_Pylori", axis=1)
y = df["H_Pylori"]

# Train Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)


def predict_hpylori(
    age, gender, abdominal_pain,
    nausea, bloating, family_history,
    unsafe_water, poor_hygiene
):

    input_data = pd.DataFrame([{
        "Age": age,
        "Gender": 1 if gender == "Male" else 0,
        "Abdominal_Pain": abdominal_pain,
        "Nausea": nausea,
        "Bloating": bloating,
        "Family_History": family_history,
        "Unsafe_Water": unsafe_water,
        "Poor_Hygiene": poor_hygiene
    }])

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    result = (
        "Simulated model: Positive"
        if prediction == 1
        else "Simulated model: Negative"
    )

    return result, f"Simulated positive-class probability: {probability*100:.2f}%"


demo = gr.Interface(
    fn=predict_hpylori,

    inputs=[
        gr.Number(label="Age", value=25),
        gr.Radio(["Male", "Female"], label="Gender"),
        gr.Radio([0, 1], label="Abdominal Pain"),
        gr.Radio([0, 1], label="Nausea"),
        gr.Radio([0, 1], label="Bloating"),
        gr.Radio([0, 1], label="Family History"),
        gr.Radio([0, 1], label="Unsafe Water"),
        gr.Radio([0, 1], label="Poor Hygiene")
    ],

    outputs=[
        gr.Textbox(label="Model Output"),
        gr.Textbox(label="Model Probability")
    ],

    title="H. pylori Prediction Helper",

    description=(
        "Educational demonstration using simulated data. "
        "This application is not a medical diagnostic tool."
    )
)

demo.launch()
