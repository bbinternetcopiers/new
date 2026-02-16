from flask import Flask, render_template, request, send_file
import subprocess, os, uuid

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        pdf = request.files["pdf"]
        level = request.form["level"]

        input_path = f"/tmp/{uuid.uuid4()}.pdf"
        output_path = f"/tmp/compressed.pdf"
        pdf.save(input_path)

        quality = {
            "low": "/prepress",
            "medium": "/ebook",
            "high": "/screen"
        }[level]

        subprocess.run([
            "gs",
            "-sDEVICE=pdfwrite",
            "-dCompatibilityLevel=1.4",
            f"-dPDFSETTINGS={quality}",
            "-dNOPAUSE",
            "-dQUIET",
            "-dBATCH",
            f"-sOutputFile={output_path}",
            input_path
        ])

        return send_file(output_path, as_attachment=True)

    return render_template("index.html")

if __name__ == "__main__":
    app.run()