def predict_charges(age, sex, bmi, children, smoker, region):
    sex = 1 if sex == "male" else 0
    smoker = 1 if smoker == "yes" else 0

    region_northeast = 1 if region == "northeast" else 0
    region_northwest = 1 if region == "northwest" else 0
    region_southeast = 1 if region == "southeast" else 0

    input_data = np.array([[age, sex, bmi, children, smoker,
                            region_northeast, region_northwest, region_southeast]])

    prediction = model.predict(input_data)[0]
    return f"Predicted Insurance Charges: ${prediction:,.2f}"
import gradio as gr

demo = gr.Interface(
    fn=predict_charges,
    inputs=[
        gr.Number(label="Age"),
        gr.Radio(["male", "female"], label="Sex"),
        gr.Number(label="BMI"),
        gr.Number(label="Children"),
        gr.Radio(["yes", "no"], label="Smoker"),
        gr.Dropdown(["southwest", "southeast", "northwest", "northeast"], label="Region")
    ],
    outputs="text",
    title="Medical Insurance Charges Prediction",
    description="Enter patient information to predict insurance charges using the trained model."
)

demo.launch()
