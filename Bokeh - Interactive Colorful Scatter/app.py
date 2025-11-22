from bokeh.plotting import figure, save
from bokeh.io import output_file, output_notebook
import numpy as np
from pathlib import Path
from datetime import datetime
import webbrowser

# --- caminho do arquivo carregado (conforme seu histórico) ---
# usamos este path como exemplo/URL local conforme solicitado
uploaded_file_path = "/mnt/data/28b939bb-08e8-4105-a43f-7267d39fe486.png"
# se precisar transformar em URL file:/// use:
uploaded_file_url = f"file://{uploaded_file_path}"

# --- habilita exibição no notebook (mantém compatibilidade) ---
output_notebook()

# --- dados aleatórios ---
x = np.random.rand(300)
y = np.random.rand(300)
colors = np.linspace(0, 1, 300)

# --- cria figura ---
p = figure(
    title="Bokeh Interactive Scatter",
    tools="pan,wheel_zoom,reset,hover",
    width=700,
    height=450
)

p.scatter(
    x,
    y,
    size=10,
    color=[f"#{int(c * 255):02x}33ff" for c in colors]
)

# --- função que salva automaticamente em HTML ---
def save_plot_to_html(plot, output_dir="outputs", name_prefix="bokeh_scatter"):
    """
    Salva um plot Bokeh em um arquivo HTML dentro de output_dir.
    Gera um nome com timestamp para evitar sobrescrita e abre no navegador.
    Retorna o caminho completo do arquivo gerado (string).
    """
    # cria pasta de saída se não existir
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # nome com timestamp
    ts = datetime.now().strftime("%d%m%Y_%H%M%S")
    filename = f"{name_prefix}_{ts}.html"
    filepath = out_dir / filename

    # configura saída para arquivo e salva
    output_file(str(filepath), title="Bokeh Interactive Scatter")
    save(plot)  # grava o HTML

    # opcional: abre automaticamente no navegador padrão
    try:
        webbrowser.open_new_tab(filepath.resolve().as_uri())
    except Exception:
        # se não for possível abrir, simplesmente retorna o caminho
        pass

    return str(filepath.resolve())

# --- salva o gráfico em HTML automaticamente ---
html_path = save_plot_to_html(p)
print("Arquivo HTML gerado em:", html_path)
print("Arquivo carregado de exemplo (local):", uploaded_file_path)
print("URL local sugerida para o arquivo carregado:", uploaded_file_url)
