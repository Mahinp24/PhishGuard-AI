
import gradio as gr


def analyze_email(email_text):
    if not email_text.strip():
        return "Please enter an email to analyze."

    return "PhishGuard-AI is being developed. The detection model is not ready yet."


app = gr.Interface(
    fn=analyze_email,
    inputs=gr.Textbox(
        lines=10,
        label="Email Content",
        placeholder="Paste the email you want to analyze here..."
    ),
    outputs=gr.Textbox(label="Analysis Results"),
    title="PhishGuard-AI",
    description="AI-powered phishing email detection.",
    submit_btn="Analyze Email"
)


if __name__ == "__main__":
    app.launch()

