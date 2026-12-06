📊 Dashboard Comercial — Accesorios Tecnológicos

Aplicación web interactiva desarrollada con Python, Streamlit, Pandas y Plotly Express para analizar las ventas individuales de una tienda de accesorios tecnológicos (Mouse, Teclados y Monitores) entre enero y abril de 2026.

Este proyecto transforma datos transaccionales en indicadores clave (KPIs) y visualizaciones dinámicas filtrables por vendedor y rango de fechas.

🚀 Características principales

Filtros globales interactivos: Selección múltiple por vendedor (Ana, Luis, Marta) y filtro por intervalo de fechas en la barra lateral.

Indicadores clave (KPIs): Cálculo dinámico de ventas totales (S/), unidades vendidas, total de operaciones y ticket promedio.

Visualizaciones interactivas con Plotly:

Ranking de vendedores: Barras horizontales con el monto vendido y porcentaje de participación.

Evolución temporal: Gráfico de líneas múltiples para comparar el desempeño mensual de cada vendedor.

Participación por producto: Gráfico de dona que muestra la distribución de ingresos por categoría.

Composición por vendedor: Barras apiladas que desglosan qué productos explican las ventas de cada miembro del equipo.

Detalle transaccional: Tabla interactiva al pie del dashboard con las operaciones filtradas.

📁 Estructura del repositorio

├── app.py                     # Código principal de la aplicación en Streamlit
├── data_ventas_detalle.csv    # Base de datos transaccional procesada
├── requirements.txt           # Dependencias del proyecto
└── README.md                  # Documentación del proyecto


🛠️ Instalación y ejecución local

Clona este repositorio en tu máquina local:

git clone https://github.com/tu-usuario/tu-repositorio.git
cd tu-repositorio


(Opcional) Crea y activa un entorno virtual:

python -m venv venv
# En Windows:
venv\Scripts\activate
# En macOS/Linux:
source venv/bin/activate


Instala las dependencias necesarias:

pip install -r requirements.txt


Ejecuta la aplicación:

streamlit run app.py


La aplicación se abrirá automáticamente en tu navegador predeterminado (generalmente en http://localhost:8501).
