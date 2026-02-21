document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("uploadForm");
    const input = document.getElementById("imageInput");
    const preview = document.getElementById("previewImage");
    const previewContainer = document.querySelector(".preview-container");
    const loading = document.getElementById("loading");
    const submitBtn = document.getElementById("submitBtn");

    let selectedFile = null;

    if (!form || !input || !submitBtn) {
        console.error("Elementos do formulário não encontrados.");
        return;
    }

    submitBtn.disabled = true;

    input.addEventListener("change", function () {
        selectedFile = this.files[0];

        if (!selectedFile) return;

        submitBtn.disabled = false;

        const reader = new FileReader();
        reader.onload = function (e) {
            preview.src = e.target.result;
            previewContainer.style.display = "block";
        };
        reader.readAsDataURL(selectedFile);
    });

    form.addEventListener("submit", async function (e) {
        e.preventDefault();

        if (!selectedFile) return;

        loading.style.display = "flex";
        submitBtn.disabled = true;
        submitBtn.innerText = "Processando...";

        const formData = new FormData();
        formData.append("image", selectedFile);

        try {
            const response = await fetch("/upload", {
                method: "POST",
                body: formData
            });

            if (!response.ok) {
                throw new Error("Erro no processamento");
            }

            const blob = await response.blob();
            const imageUrl = URL.createObjectURL(blob);

            // Atualiza preview
            preview.src = imageUrl;

            // Cria link invisível para download automático
            const a = document.createElement("a");
            a.href = imageUrl;
            a.download = "no-bg.png";
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);

        } catch (error) {
            alert("Erro ao processar imagem.");
        }

        loading.style.display = "none";
        submitBtn.disabled = false;
        submitBtn.innerText = "Remover Fundo";
    });

});