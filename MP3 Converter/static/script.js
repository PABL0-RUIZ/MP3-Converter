document.addEventListener('DOMContentLoaded', () => {
    const downloadBtn = document.getElementById('downloadBtn');
    const urlInput = document.getElementById('urlInput');
    const pasteBtn = document.getElementById('pasteBtn');
    const statusMessage = document.getElementById('statusMessage');
    const btnText = document.querySelector('.btn-text');
    const btnLoader = document.querySelector('.btn-loader');

    // Paste functionality
    pasteBtn.addEventListener('click', async () => {
        try {
            const text = await navigator.clipboard.readText();
            urlInput.value = text;
        } catch (err) {
            console.error('Failed to read clipboard', err);
        }
    });

    downloadBtn.addEventListener('click', async () => {
        const url = urlInput.value.trim();

        if (!url) {
            showStatus('Por favor ingresa una URL válida', 'error');
            return;
        }

        // UI Loading State
        setLoading(true);
        showStatus('', 'hidden'); // Hide previous status

        // Ocultar botón de descarga previo
        document.getElementById('downloadArea').classList.add('hidden');

        try {
            const response = await fetch('/download', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ url: url })
            });

            const data = await response.json();

            if (response.ok) {
                showStatus(`¡Éxito! ${data.title} convertido.`, 'success');

                // Mostrar botón de descarga visible
                if (data.download_url) {
                    const downloadArea = document.getElementById('downloadArea');
                    const downloadLink = document.getElementById('downloadLink');

                    downloadLink.href = data.download_url;
                    downloadLink.download = data.filename;

                    downloadArea.classList.remove('hidden');

                    // Auto-descarga: Simula clic en el enlace
                    downloadLink.click();
                }

                // Limpiar input
                urlInput.value = '';
            } else {
                showStatus(`Error: ${data.error || 'Algo salió mal'}`, 'error');
            }

        } catch (error) {
            showStatus('Error de conexión con el servidor', 'error');
            console.error(error);
        } finally {
            setLoading(false);
        }
    });

    function setLoading(isLoading) {
        downloadBtn.disabled = isLoading;
        if (isLoading) {
            btnText.classList.add('hidden');
            btnLoader.classList.remove('hidden');
        } else {
            btnText.classList.remove('hidden');
            btnLoader.classList.add('hidden');
        }
    }

    function showStatus(message, type) {
        statusMessage.textContent = message;
        statusMessage.className = 'status-message'; // reset

        if (type === 'hidden') {
            statusMessage.classList.add('hidden');
            return;
        }

        statusMessage.classList.remove('hidden');
        if (type === 'success') {
            statusMessage.classList.add('status-success');
        } else if (type === 'error') {
            statusMessage.classList.add('status-error');
        }
    }
});
