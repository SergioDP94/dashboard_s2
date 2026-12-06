import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Configuración básica de la página y colores del curso
st.set_page_config(page_title="Dashboard Comercial", layout="wide")
px.defaults.template = "plotly_white"
px.defaults.color_discrete_sequence = ["#159A9C", "#EF795F", "#E7B65C"]

st.title("Dashboard Comercial — Accesorios Tecnológicos")

# 2. Cargar datos y restaurar el tipo fecha (el CSV lo guarda como texto)
data = pd.read_csv("data_ventas_detalle.csv")
data["fecha"] = pd.to_datetime(data["fecha"])

# 3. Controles laterales (Sección 11 y 13)
st.sidebar.header("Filtros")

lista_vendedores = sorted(data["vendedor"].unique())
vendedores_elegidos = st.sidebar.multiselect(
    "Vendedores:",
    options=lista_vendedores,
    default=lista_vendedores
)

fecha_min = data["fecha"].min().date()
fecha_max = data["fecha"].max().date()

rango_fechas = st.sidebar.date_input(
    "Periodo:",
    value=(fecha_min, fecha_max),
    min_value=fecha_min,
    max_value=fecha_max
)

# 4. Aplicar filtros combinados para crear la tabla 'seleccion'
seleccion = data[data["vendedor"].isin(vendedores_elegidos)]

# Verificar que el usuario haya seleccionado tanto fecha de inicio como de fin
if len(rango_fechas) == 2:
    inicio = pd.to_datetime(rango_fechas[0])
    fin = pd.to_datetime(rango_fechas[1])
    seleccion = seleccion[seleccion["fecha"].between(inicio, fin)]

# Evitar errores si los filtros dejan la tabla vacía
if seleccion.empty:
    st.warning("No hay operaciones registradas para los filtros seleccionados.")
    st.stop()

# 5. Indicadores generales (Sección 4) calculados desde 'seleccion'
ventas_totales = seleccion["ventas"].sum()
unidades_totales = seleccion["unidades"].sum()
operaciones = len(seleccion)
ticket_promedio = seleccion["ventas"].mean()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Ventas totales", f"S/ {ventas_totales:,.0f}")
col2.metric("Unidades vendidas", f"{unidades_totales}")
col3.metric("Operaciones", f"{operaciones}")
col4.metric("Ticket promedio", f"S/ {ticket_promedio:,.2f}")

st.divider()

# 6. Zona central: Ranking y Evolución (Secciones 5 y 6)
col_izq, col_der = st.columns(2)

with col_izq:
    por_vendedor = seleccion.groupby("vendedor", as_index=False)["ventas"].sum()
    por_vendedor = por_vendedor.sort_values("ventas", ascending=False)
    por_vendedor["porcentaje"] = (por_vendedor["ventas"] / ventas_totales * 100).round(1)
    por_vendedor["etiqueta"] = por_vendedor.apply(
        lambda r: f"S/ {r['ventas']} ({r['porcentaje']}%)", axis=1
    )

    fig_ranking = px.bar(
        por_vendedor,
        x="ventas",
        y="vendedor",
        orientation="h",
        text="etiqueta",
        title="Ventas y % de contribución por vendedor",
        labels={"ventas": "Ventas (S/)", "vendedor": "Vendedor"}
    )
    fig_ranking.update_yaxes(autorange="reversed")
    st.plotly_chart(fig_ranking, use_container_width=True)

with col_der:
    por_mes = seleccion.groupby(["mes", "vendedor"], as_index=False)["ventas"].sum()
    por_mes = por_mes.sort_values("mes")

    fig_lineas = px.line(
        por_mes,
        x="mes",
        y="ventas",
        color="vendedor",
        markers=True,
        title="Evolución mensual por vendedor",
        labels={"mes": "Mes", "ventas": "Ventas (S/)", "vendedor": "Vendedor"}
    )
    st.plotly_chart(fig_lineas, use_container_width=True)

# 7. Zona de composición: Dona y Barras apiladas (Secciones 7 y 8)
col_izq2, col_der2 = st.columns(2)

with col_izq2:
    por_producto = seleccion.groupby("producto", as_index=False)["ventas"].sum()

    fig_dona = px.pie(
        por_producto,
        names="producto",
        values="ventas",
        hole=0.5,
        title="Participación en las ventas por producto",
        labels={"producto": "Producto", "ventas": "Ventas (S/)"}
    )
    st.plotly_chart(fig_dona, use_container_width=True)

with col_der2:
    mezcla = seleccion.groupby(["vendedor", "producto"], as_index=False)["ventas"].sum()

    fig_mezcla = px.bar(
        mezcla,
        x="vendedor",
        y="ventas",
        color="producto",
        barmode="stack",
        title="Composición de ventas por vendedor",
        labels={"vendedor": "Vendedor", "ventas": "Ventas (S/)", "producto": "Producto"}
    )
    st.plotly_chart(fig_mezcla, use_container_width=True)

# 8. Detalle de operaciones (Sección 13)
st.subheader("Detalle de operaciones filtradas")
tabla_mostrar = seleccion.copy()
tabla_mostrar["fecha"] = tabla_mostrar["fecha"].dt.strftime("%Y-%m-%d")
st.dataframe(tabla_mostrar, use_container_width=True, hide_index=True)