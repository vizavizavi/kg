document.getElementById('upload-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    console.log("FormData entries:", [...formData.entries()]);

    try {
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            console.error("Server error:", response.status);
            const errorText = await response.text();
            console.error("Error response:", errorText);
            return;
        }

        const result = await response.json();
        console.log("Response:", result);

        document.getElementById('artifacts-video').href = result.artifacts_video;
        document.getElementById('graph-image').href = result.graph_image;
        document.getElementById('max-error-frame').textContent = result.max_error_frame;

        document.getElementById('preview-video').src = result.artifacts_video;
        document.getElementById('preview-graph').src = result.graph_image;

        document.getElementById('result').style.display = 'block';
    } catch (err) {
        console.error("Fetch error:", err);
    }
});