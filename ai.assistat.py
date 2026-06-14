import streamlit as st

try:
    import ollama
    OLLAMA_AVAILABLE = True
except ModuleNotFoundError:
    ollama = None
    OLLAMA_AVAILABLE = False

st.set_page_config(page_title="AI Gym Assistant", layout="wide")

st.title("🏋️ AI Gym Assistant")

with st.sidebar:
    st.title("💪 Fitness Tools")
    st.info("AI Gym Assistant")
    st.write("✔ BMI Calculator")
    st.write("✔ Diet Planner")
    st.write("✔ Workout Generator")


def gym_trainer(question: str) -> str:
    if not question:
        return "Please enter a fitness question or choose a plan."

    if not OLLAMA_AVAILABLE:
        return (
            "Ollama is not installed in this Python environment. "
            "Install it with `pip install ollama` or run this app where Ollama is available.\n\n"
            f"Your question was: {question}"
        )

    try:
        response = ollama.chat(
            model="mistral",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a professional gym trainer.\n\n"
                        "Rules:\n"
                        "- Be friendly\n"
                        "- Give workout plans\n"
                        "- Give diet plans\n"
                        "- Help with weight loss\n"
                        "- Help with muscle gain\n"
                    ),
                },
                {"role": "user", "content": question},
            ],
        )
    except Exception as exc:
        return f"Error calling Ollama: {exc}"

    if isinstance(response, str):
        return response

    if isinstance(response, dict):
        if "message" in response and isinstance(response["message"], dict):
            return response["message"].get("content", str(response))
        if "content" in response:
            return response["content"]
        if "choices" in response and isinstance(response["choices"], list):
            choice = response["choices"][0]
            if isinstance(choice, dict):
                if "message" in choice and isinstance(choice["message"], dict):
                    return choice["message"].get("content", str(response))
                return choice.get("content", str(response))

    return str(response)

st.subheader("Ask your fitness question")
question = st.text_area(
    "Ask Your Fitness Question",
    placeholder="Example: Give me a 7-day weight loss plan",
    key="fitness_question",
)

if st.button("Send"):
    st.write(gym_trainer(question))

st.subheader("Workout Generator")
goal = st.selectbox(
    "Select Goal",
    ["Weight Loss", "Muscle Gain", "General Fitness"],
)

if st.button("Generate Plan"):
    prompt = f"Create a workout plan for {goal}"
    st.write(gym_trainer(prompt))

if st.button("Diet Plan"):
    prompt = f"Create a diet plan for {goal}"
    st.write(gym_trainer(prompt))

st.subheader("BMI Calculator")
weight = st.number_input("Weight (kg)", 30.0, 200.0, 70.0)
height = st.number_input("Height (cm)", 100.0, 250.0, 170.0)

if st.button("Calculate BMI"):
    bmi = weight / ((height / 100) ** 2)
    st.success(f"Your BMI is {bmi:.2f}")
