from flask import Flask, render_template, request, send_file
from rembg import remove
from PIL import Image
import os
import uuid
from flask import after_this_request
from io import BytesIO
from flask import jsonify




app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["OUTPUT_FOLDER"] = OUTPUT_FOLDER

# Criar pasta outputs se não existir
os.makedirs(OUTPUT_FOLDER, exist_ok=True)



ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS



@app.route("/")
def home():
    return render_template("index.html")



@app.route("/upload", methods=["POST"])
def upload():
    if "image" not in request.files:
        return jsonify({"error": "Nenhuma imagem enviada"}), 400

    file = request.files["image"]

    if file.filename == "":
        return jsonify({"error": "Nome de arquivo inválido"}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Formato não permitido"}), 400

    input_image = Image.open(file.stream)
    output_image = remove(input_image)

    img_io = BytesIO()
    output_image.save(img_io, format="PNG")
    img_io.seek(0)

    return send_file(
        img_io,
        mimetype="image/png"
    )


    app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB



    @after_this_request
    def cleanup(response):
        try:
            if os.path.exists(input_path):
                os.remove(input_path)
            if os.path.exists(output_path):
                os.remove(output_path)
        except Exception as e:
            print("Erro ao limpar arquivos:", e)
        return response

    return send_file(output_path, as_attachment=True)




if __name__ == "__main__":
    app.run(debug=True)
