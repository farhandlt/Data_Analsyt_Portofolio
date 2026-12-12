import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import os

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="Dashboard Analisis E-Commerce",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ==========================================
# 2. LOAD DATA TUNGGAL (main_data.csv)
# ==========================================
@st.cache_data
def load_data():
    file_path = os.path.join(BASE_DIR, 'main_data.csv')
    df = pd.read_csv(file_path)

    # Konversi kolom tanggal ke datetime
    date_cols = [
        'order_purchase_timestamp',
        'order_delivered_customer_date',
        'order_estimated_delivery_date'
    ]
    for col in date_cols:
        df[col] = pd.to_datetime(df[col])

    df['product_category_name_english'] = df['product_category_name_english'].fillna('unknown')
    return df

try:
    df = load_data()
except FileNotFoundError:
    st.error(f"❌ File `main_data.csv` tidak ditemukan di folder: `{BASE_DIR}`. Pastikan file sudah diletakkan sejajar dengan `Dashboard.py`.")
    st.stop()

# ==========================================
# 3. SIDEBAR FILTER INTERAKTIF
# ==========================================
st.sidebar.header("🎛️ Filter Analisis Data")

min_date = df['order_purchase_timestamp'].min().date()
max_date = df['order_purchase_timestamp'].max().date()

default_start = max(min_date, pd.to_datetime('2017-01-01').date())
default_end = min(max_date, pd.to_datetime('2018-08-31').date())

date_range = st.sidebar.date_input(
    "Rentang Waktu Pembelian:",
    value=(default_start, default_end),
    min_value=min_date,
    max_value=max_date
)

if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = default_start, default_end

all_statuses = df['order_status'].dropna().unique().tolist()
selected_status = st.sidebar.multiselect(
    "Status Pesanan (Analisis Revenue):",
    options=all_statuses,
    default=['delivered'] if 'delivered' in all_statuses else all_statuses
)

top_n_cat = st.sidebar.slider("Jumlah Top Kategori Produk:", min_value=3, max_value=15, value=5)
top_n_state = st.sidebar.slider("Jumlah Top Negara Bagian (State):", min_value=3, max_value=15, value=5)

st.sidebar.markdown("---")
st.sidebar.info(
    "**Identitas Peneliti:**\n"
    "- **Nama:** Muhammad Farhan Dalimunte\n"
    "- **ID Dicoding:** DS012B6Y1144"
)

# ==========================================
# 4. HEADER & KPI METRICS UTAMA
# ==========================================
st.title("📊 Dashboard Analisis Data E-Commerce Public")
st.markdown(
    f"Hasil analisis performa kategori produk serta dampak keterlambatan pengiriman "
    f"terhadap kepuasan pelanggan periode **{start_date.strftime('%d %b %Y')}** hingga **{end_date.strftime('%d %b %Y')}**."
)

# Filter berdasarkan tanggal
df_date = df[
    (df['order_purchase_timestamp'].dt.date >= start_date) &
    (df['order_purchase_timestamp'].dt.date <= end_date)
].copy()

# Filter berdasarkan status pesanan untuk Revenue & AOV
df_p1 = df_date[df_date['order_status'].isin(selected_status)].copy()

total_revenue_all = df_p1['total_price'].sum()
total_orders_all = df_p1['order_id'].nunique()
avg_aov_all = total_revenue_all / total_orders_all if total_orders_all > 0 else 0

# Rata-rata review unik per order_id
df_reviews_unique = df_date[['order_id', 'review_score']].drop_duplicates(subset=['order_id'])
avg_review_score = df_reviews_unique['review_score'].mean() if not df_reviews_unique.empty else 0

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("💰 Total Pendapatan (Revenue)", f"R$ {total_revenue_all:,.2f}")
with col2:
    st.metric("📦 Total Pesanan", f"{total_orders_all:,}")
with col3:
    st.metric("💳 Rata-rata Nilai Transaksi (AOV)", f"R$ {avg_aov_all:,.2f}")
with col4:
    st.metric("⭐ Rata-rata Skor Ulasan", f"{avg_review_score:.2f} / 5.0")

st.markdown("---")

# ==========================================
# 5. VISUALISASI PERTANYAAN BISNIS 1
# ==========================================
st.subheader("1️⃣ Top Kategori Produk dengan Revenue Tertinggi (AOV di Atas Rata-Rata)")
st.markdown(
    "> **Pertanyaan Bisnis 1:** Kategori produk apa saja yang menghasilkan total pendapatan (*revenue*) tertinggi "
    "serta memiliki rata-rata nilai transaksi (*Average Order Value*) di atas rata-rata keseluruhan?"
)

df_p1_valid = df_p1.dropna(subset=['total_price'])

if not df_p1_valid.empty:
    category_stats = df_p1_valid.groupby('product_category_name_english', as_index=False).agg(
        total_revenue=('total_price', 'sum'),
        total_orders=('order_id', 'nunique')
    )
    category_stats['average_order_value'] = category_stats['total_revenue'] / category_stats['total_orders']
    overall_cat_aov = category_stats['average_order_value'].mean()

    filtered_categories = category_stats[category_stats['average_order_value'] > overall_cat_aov]
    top_categories = filtered_categories.sort_values(by='total_revenue', ascending=False).head(top_n_cat)

    col_chart1, col_detail1 = st.columns([2, 1])

    with col_chart1:
        fig1 = px.bar(
            top_categories.sort_values(by='total_revenue', ascending=True),
            x='total_revenue',
            y='product_category_name_english',
            orientation='h',
            text='total_revenue',
            color='average_order_value',
            color_continuous_scale='Viridis',
            labels={
                'total_revenue': 'Total Revenue (BRL)',
                'product_category_name_english': 'Kategori Produk',
                'average_order_value': 'AOV (BRL)'
            },
            title=f"Top {top_n_cat} Kategori Revenue Tertinggi (Syarat: AOV > R$ {overall_cat_aov:,.2f})"
        )
        fig1.update_traces(texttemplate='R$ %{text:,.0f}', textposition='outside')
        fig1.update_layout(xaxis_range=[0, top_categories['total_revenue'].max() * 1.2], height=420)
        st.plotly_chart(fig1, use_container_width=True)

    with col_detail1:
        st.markdown(f"**Benchmark Rata-rata AOV Kategori:** `R$ {overall_cat_aov:,.2f}`")
        st.dataframe(
            top_categories[['product_category_name_english', 'total_revenue', 'average_order_value']]
            .rename(columns={
                'product_category_name_english': 'Kategori',
                'total_revenue': 'Revenue (R$)',
                'average_order_value': 'AOV (R$)'
            })
            .style.format({'Revenue (R$)': '{:,.2f}', 'AOV (R$)': '{:,.2f}'}),
            use_container_width=True,
            hide_index=True
        )
        st.success(
            f"**Insight Utama:** Kategori **{top_categories.iloc[0]['product_category_name_english']}** "
            f"memimpin pendapatan dengan nilai **R$ {top_categories.iloc[0]['total_revenue']:,.2f}**, sementara kategori "
            f"**{top_categories.sort_values(by='average_order_value', ascending=False).iloc[0]['product_category_name_english']}** "
            f"mencatatkan nilai transaksi per pesanan (AOV) tertinggi."
        )
else:
    st.warning("Tidak ada data yang sesuai dengan filter status pesanan atau tanggal yang dipilih.")

st.markdown("---")

# ==========================================
# 6. VISUALISASI PERTANYAAN BISNIS 2
# ==========================================
st.subheader("2️⃣ Pengaruh Keterlambatan Pengiriman terhadap Ulasan Negatif (Skor 1–2)")
st.markdown(
    "> **Pertanyaan Bisnis 2:** Seberapa besar pengaruh keterlambatan pengiriman (selisih hari aktual vs estimasi) "
    "terhadap penurunan skor ulasan pelanggan (`review_score` 1–2) di negara bagian dengan volume pesanan tertinggi?"
)

# Ambil data unik per order_id agar perhitungan pengiriman tidak terduplikasi multi-kategori
df_p2 = df_date.dropna(subset=['order_delivered_customer_date', 'order_estimated_delivery_date', 'review_score']) \
               .drop_duplicates(subset=['order_id']).copy()

if not df_p2.empty:
    df_p2['delivery_delay_days'] = (df_p2['order_delivered_customer_date'] - df_p2['order_estimated_delivery_date']).dt.days
    df_p2['Status Pengiriman'] = np.where(df_p2['delivery_delay_days'] > 0, 'Terlambat (Delay > 0)', 'Tepat Waktu / Lebih Cepat')

    top_states = df_p2['customer_state'].value_counts().head(top_n_state).index.tolist()
    df_p2_top = df_p2[df_p2['customer_state'].isin(top_states)].copy()
    df_p2_top['is_negative_review'] = np.where(df_p2_top['review_score'] <= 2, 1, 0)

    delay_summary = df_p2_top.groupby(['customer_state', 'Status Pengiriman'], as_index=False).agg(
        total_orders=('order_id', 'nunique'),
        negative_reviews=('is_negative_review', 'sum')
    )
    delay_summary['negative_review_rate'] = (delay_summary['negative_reviews'] / delay_summary['total_orders']) * 100

    delay_summary['customer_state'] = pd.Categorical(delay_summary['customer_state'], categories=top_states, ordered=True)
    delay_summary = delay_summary.sort_values('customer_state')

    col_chart2, col_detail2 = st.columns([2, 1])

    with col_chart2:
        fig2 = px.bar(
            delay_summary,
            x='customer_state',
            y='negative_review_rate',
            color='Status Pengiriman',
            barmode='group',
            text='negative_review_rate',
            color_discrete_map={
                'Tepat Waktu / Lebih Cepat': '#2E86C1',
                'Terlambat (Delay > 0)': '#E74C3C'
            },
            labels={
                'customer_state': 'Negara Bagian (State)',
                'negative_review_rate': 'Rasio Ulasan Negatif (%)'
            },
            title=f"Perbandingan Persentase Ulasan Negatif di Top {top_n_state} Negara Bagian"
        )
        fig2.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        fig2.update_layout(yaxis_range=[0, 100], height=420)
        st.plotly_chart(fig2, use_container_width=True)

    with col_detail2:
        pivot_delay = delay_summary.pivot(
            index='customer_state',
            columns='Status Pengiriman',
            values='negative_review_rate'
        ).reset_index()
        st.markdown("**Tabel Rasio Ulasan Negatif (%):**")
        st.dataframe(
            pivot_delay.style.format({
                'Tepat Waktu / Lebih Cepat': '{:.2f}%',
                'Terlambat (Delay > 0)': '{:.2f}%'
            }),
            use_container_width=True,
            hide_index=True
        )
        st.error(
            "**Insight Utama:** Keterlambatan pengiriman memicu lonjakan ulasan negatif secara drastis (dari kisaran **10–14%** "
            "saat tepat waktu menjadi **52–73%** saat terlambat). Negara bagian **RJ (Rio de Janeiro)** menjadi wilayah paling "
            "sensitif terhadap keterlambatan logistik."
        )
else:
    st.warning("Data pengiriman tidak tersedia pada rentang tanggal yang dipilih.")