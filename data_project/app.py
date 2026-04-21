from flask import Flask, render_template, request
import pandas as pd
import plotly.express as px

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    table = None
    plot = None
    insight = ""

    if request.method == "POST":
        file = request.files["file"]
        df = pd.read_csv(file)

        # preview
        table = df.head(20).to_html()

        # simple chart (first numeric column)
        numeric_cols = df.select_dtypes(include="number").columns
        if len(numeric_cols) > 0:
            fig = px.histogram(df, x=numeric_cols[0])
            plot = fig.to_html()

        # simple insight
        insight = "Dataset loaded successfully. Some columns show distribution patterns."

    return render_template("index.html", table=table, plot=plot, insight=insight)

if __name__ == "__main__":
    app.run(debug=True)