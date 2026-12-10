import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from io import BytesIO
import warnings

warnings.filterwarnings("ignore", category=UserWarning, module="matplotlib")

# =========================================================
# PAGE CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="Insight Studio | Data Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# PROFESSIONAL THEME
# =========================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

    :root {
        --ink: #17233B;
        --muted: #68758B;
        --primary: #3157D5;
        --accent: #13A89E;
        --surface: #FFFFFF;
        --canvas: #F4F7FC;
        --line: #E5EAF3;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }
    .stApp {
        background: var(--canvas);
        color: var(--ink);
    }
    [data-testid="stHeader"] {
        background: rgba(244,247,252,0.88);
    }
    [data-testid="stSidebar"] {
        background: #101C35;
        border-right: 1px solid #263653;
    }
    [data-testid="stSidebar"] * {
        color: #EAF0FF;
    }
    [data-testid="stSidebar"] [data-testid="stFileUploader"] section {
        background: #1A2948;
        border: 1px dashed #60739A;
    }
    [data-testid="stSidebar"] [data-testid="stFileUploader"] small {
        color: #B8C5DD !important;
    }
    [data-testid="stSidebar"] .stRadio label {
        padding: 7px 10px;
        border-radius: 9px;
    }
    h1, h2, h3 {
        font-family: 'Manrope', sans-serif !important;
        color: var(--ink);
        letter-spacing: -0.035em;
    }
    h1 { font-weight: 800 !important; }
    h2, h3 { font-weight: 700 !important; }
    p, li { color: #526078; }
    .hero {
        padding: 34px 36px;
        border-radius: 22px;
        background: linear-gradient(115deg, #142342 0%, #244B9B 58%, #267F91 100%);
        color: white;
        margin: 8px 0 24px 0;
        box-shadow: 0 14px 35px rgba(25, 49, 95, 0.15);
    }
    .hero h1, .hero h2, .hero p, .hero span {
        color: white !important;
    }
    .hero h1 {
        font-size: 2.25rem;
        line-height: 1.2;
        margin: 8px 0 10px 0;
    }
    .hero p {
        color: #DCE7FF !important;
        max-width: 760px;
        margin-bottom: 0;
        font-size: 1.02rem;
    }
    .eyebrow {
        text-transform: uppercase;
        letter-spacing: .15em;
        font-size: .72rem;
        font-weight: 700;
        color: #B8D9FF !important;
    }
    .section-intro {
        color: var(--muted);
        margin-top: -8px;
        margin-bottom: 22px;
    }
    .metric-card {
        background: var(--surface);
        border: 1px solid var(--line);
        border-radius: 16px;
        padding: 18px 20px;
        box-shadow: 0 5px 18px rgba(31, 52, 91, .045);
        min-height: 112px;
    }
    .metric-label {
        color: #748198;
        font-size: .78rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: .08em;
    }
    .metric-value {
        color: var(--ink);
        font-family: 'Manrope', sans-serif;
        font-size: 1.8rem;
        font-weight: 800;
        margin-top: 5px;
    }
    .metric-note {
        color: #8792A5;
        font-size: .78rem;
    }
    div[data-testid="stForm"], div[data-testid="stVerticalBlockBorderWrapper"] {
        background: white;
        border: 1px solid var(--line);
        border-radius: 16px;
        padding: 18px;
    }
    .stButton button, .stFormSubmitButton button {
        background: linear-gradient(100deg, #3157D5, #267F91);
        color: white;
        border: 0;
        border-radius: 10px;
        font-weight: 700;
        padding: .55rem 1.15rem;
        box-shadow: 0 5px 12px rgba(49,87,213,.16);
    }
    .stButton button:hover, .stFormSubmitButton button:hover {
        color: white;
        border: 0;
        filter: brightness(1.06);
    }
    div[data-testid="stDataFrame"], div[data-testid="stTable"] {
        border: 1px solid var(--line);
        border-radius: 12px;
        overflow: hidden;
    }
    [data-testid="stPlotlyChart"], [data-testid="stImage"] {
        background: white;
        border-radius: 14px;
    }
    hr { border-color: var(--line); }
    </style>
    """,
    unsafe_allow_html=True,
)

sns.set_theme(style="whitegrid", context="notebook", palette="deep")
CHART_COLORS = ["#3157D5", "#13A89E", "#F0A44B", "#8A72D6", "#E16B83"]


# =========================================================
# HELPERS
# =========================================================
@st.cache_data(show_spinner=False)
def load_data(file_bytes):
    return pd.read_csv(BytesIO(file_bytes))


def hero(eyebrow, title, description):
    st.markdown(
        f"""
        <div class="hero">
            <div class="eyebrow">{eyebrow}</div>
            <h1>{title}</h1>
            <p>{description}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_card(label, value, note=""):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_axis(ax, title, xlabel=None, ylabel=None):
    ax.set_title(title, fontsize=12, fontweight="bold", color="#17233B", pad=14)
    if xlabel:
        ax.set_xlabel(xlabel, color="#68758B")
    if ylabel:
        ax.set_ylabel(ylabel, color="#68758B")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=.2)


def show_figure(fig):
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


def show_dataset_overview(data):
    st.markdown("### Dataset overview")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Total records", f"{len(data):,}", "Rows in uploaded dataset")
    with c2:
        metric_card("Total columns", f"{len(data.columns):,}", "Available variables")
    with c3:
        metric_card("Missing cells", f"{int(data.isna().sum().sum()):,}", "Across all columns")
    with c4:
        metric_card("Duplicate rows", f"{int(data.duplicated().sum()):,}", "Exact duplicate records")


def get_plot_sample(data, limit=5000):
    if len(data) > limit:
        return data.sample(n=limit, random_state=42)
    return data.copy()


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================
with st.sidebar:
    st.markdown(
        """
        <div style="padding:10px 4px 22px 4px;">
            <div style="font-size:1.55rem;font-weight:800;color:white;font-family:Manrope,sans-serif;">
                ◈ Insight Studio
            </div>
            <div style="font-size:.78rem;color:#AFC0DE;letter-spacing:.08em;">
                DATA ANALYTICS WORKSPACE
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("#### WORKSPACE")
    page = st.radio(
        "Navigate",
        ["Overview", "Univariate Analysis", "Bivariate Analysis", "Multivariate Analysis"],
        label_visibility="collapsed",
        key="navigation",
    )
    st.divider()
    st.markdown("#### YOUR DATA")
    uploaded_file = st.file_uploader(
        "Upload a CSV dataset",
        type=["csv"],
        help="Choose a CSV file from your computer.",
    )
    st.caption("CSV files only · Your file is processed in this app session.")


# =========================================================
# WELCOME / OVERVIEW
# =========================================================
if page == "Overview":
    hero(
        "YOUR DATA, MADE CLEAR",
        "Turn raw data into useful insights.",
        "A clean, interactive workspace to explore distributions, compare variables, "
        "and uncover relationships in your dataset.",
    )

    st.markdown("### Explore your analysis workspace")
    cards = st.columns(3)
    feature_data = [
        ("01", "Univariate analysis", "Understand individual variables with distributions, category counts and boxplots."),
        ("02", "Bivariate analysis", "Compare two variables and identify trends, differences and associations."),
        ("03", "Multivariate analysis", "Explore several numeric variables using pairplots and correlation heatmaps."),
    ]
    for col, (number, title, description) in zip(cards, feature_data):
        with col:
            st.markdown(
                f"""
                <div class="metric-card" style="min-height:190px;">
                    <div class="metric-label">ANALYSIS {number}</div>
                    <div style="font-family:Manrope,sans-serif;font-weight:800;font-size:1.1rem;color:#17233B;margin:12px 0 8px;">
                        {title}
                    </div>
                    <div style="font-size:.9rem;color:#68758B;line-height:1.55;">{description}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("")
    if uploaded_file is not None:
        st.success(f"Dataset selected: **{uploaded_file.name}**. Choose an analysis page from the sidebar.")
    else:
        st.info("To get started, upload a CSV file using the sidebar.")
    st.markdown("---")
    st.caption("INSIGHT STUDIO  •  Interactive exploratory data analysis")


# =========================================================
# LOAD DATA FOR ANALYSIS PAGES
# =========================================================
else:
    if uploaded_file is None:
        hero(
            "ANALYSIS WORKSPACE",
            "Your dataset is one step away.",
            "Upload a CSV file in the sidebar to unlock the interactive analysis tools.",
        )
        st.info("No dataset uploaded yet. Add a CSV file in the sidebar to continue.")
        st.stop()

    try:
        data = load_data(uploaded_file.getvalue())
    except Exception as exc:
        st.error(f"Unable to read this CSV file: {exc}")
        st.stop()

    if data.empty:
        st.warning("The uploaded CSV contains no records.")
        st.stop()

    numeric_columns = data.select_dtypes(include="number").columns.tolist()
    categorical_columns = data.select_dtypes(include=["object", "category", "bool"]).columns.tolist()
    plot_data = get_plot_sample(data)

    with st.sidebar:
        st.success("Dataset loaded")
        st.caption(f"**File:** {uploaded_file.name}")
        st.caption(f"**Rows:** {len(data):,}  ·  **Columns:** {len(data.columns):,}")

    # -----------------------------------------------------
    # UNIVARIATE
    # -----------------------------------------------------
    if page == "Univariate Analysis":
        hero(
            "01 / SINGLE-VARIABLE EXPLORATION",
            "Univariate analysis",
            "Study the distribution, spread and frequency of individual variables.",
        )
        show_dataset_overview(data)

        st.markdown("### Configure your visualizations")
        with st.form("univariate_form"):
            left, right = st.columns(2)
            with left:
                hist_col = st.selectbox("Histogram · Numeric variable", numeric_columns) if numeric_columns else None
                box_col = st.selectbox("Boxplot · Numeric variable", numeric_columns, key="uni_box") if numeric_columns else None
            with right:
                count_col = st.selectbox("Category frequency · Categorical variable", categorical_columns) if categorical_columns else None
                pie_col = st.selectbox("Composition · Categorical variable", categorical_columns, key="uni_pie") if categorical_columns else None
            show_kde = st.checkbox("Overlay a KDE density curve on the histogram", value=False, disabled=not bool(numeric_columns))
            submitted = st.form_submit_button("Generate analysis", use_container_width=True)

        if submitted:
            fig, axes = plt.subplots(2, 2, figsize=(15, 9))
            fig.patch.set_facecolor("white")

            if hist_col:
                values = pd.to_numeric(plot_data[hist_col], errors="coerce").dropna()
                axes[0, 0].hist(values, bins=30, color=CHART_COLORS[0], edgecolor="white", alpha=.9)
                if show_kde and len(values) > 1 and values.nunique() > 1:
                    sns.kdeplot(x=values, ax=axes[0, 0], color=CHART_COLORS[1], linewidth=2)
                style_axis(axes[0, 0], f"Distribution of {hist_col}", hist_col, "Frequency")
            else:
                axes[0, 0].set_visible(False)

            if count_col:
                counts = data[count_col].astype("string").fillna("Missing").value_counts().head(15).sort_values()
                axes[0, 1].barh(counts.index.astype(str), counts.values, color=CHART_COLORS[1])
                style_axis(axes[0, 1], f"Top categories · {count_col}", "Count", None)
            else:
                axes[0, 1].set_visible(False)

            if pie_col:
                counts = data[pie_col].astype("string").fillna("Missing").value_counts().head(6)
                axes[1, 0].pie(
                    counts.values,
                    labels=counts.index.astype(str),
                    autopct="%1.1f%%",
                    startangle=90,
                    colors=CHART_COLORS,
                    wedgeprops={"edgecolor": "white", "linewidth": 2},
                    textprops={"fontsize": 9},
                )
                axes[1, 0].set_title(f"Category composition · {pie_col}", fontweight="bold", color="#17233B")
            else:
                axes[1, 0].set_visible(False)

            if box_col:
                values = pd.to_numeric(plot_data[box_col], errors="coerce").dropna()
                axes[1, 1].boxplot(
                    values,
                    vert=True,
                    patch_artist=True,
                    boxprops={"facecolor": "#DCE6FF", "edgecolor": CHART_COLORS[0]},
                    medianprops={"color": CHART_COLORS[1], "linewidth": 2},
                    whiskerprops={"color": "#68758B"},
                    capprops={"color": "#68758B"},
                )
                style_axis(axes[1, 1], f"Spread and outliers · {box_col}", None, box_col)
                axes[1, 1].set_xticks([])
            else:
                axes[1, 1].set_visible(False)

            show_figure(fig)

    # -----------------------------------------------------
    # BIVARIATE
    # -----------------------------------------------------
    elif page == "Bivariate Analysis":
        hero(
            "02 / TWO-VARIABLE EXPLORATION",
            "Bivariate analysis",
            "Investigate how two variables move, differ or relate to one another.",
        )
        show_dataset_overview(data)

        if not numeric_columns:
            st.warning("This dataset has no numeric columns. Bivariate plots on this page require at least one numeric variable.")
            st.stop()

        st.markdown("### Configure your visualizations")
        with st.form("bivariate_form"):
            c1, c2 = st.columns(2)
            with c1:
                line_x = st.selectbox("Line plot · X axis", numeric_columns)
                scatter_x = st.selectbox("Scatter plot · X axis", numeric_columns, key="bi_scatter_x")
                bar_x = st.selectbox("Bar chart · Category", categorical_columns) if categorical_columns else None
                box_x = st.selectbox("Boxplot · Category", categorical_columns, key="bi_box_x") if categorical_columns else None
            with c2:
                line_y = st.selectbox("Line plot · Y axis", numeric_columns, key="bi_line_y")
                scatter_y = st.selectbox("Scatter plot · Y axis", numeric_columns, key="bi_scatter_y")
                bar_y = st.selectbox("Bar chart · Numeric value", numeric_columns, key="bi_bar_y")
                box_y = st.selectbox("Boxplot · Numeric value", numeric_columns, key="bi_box_y")
            submitted = st.form_submit_button("Generate analysis", use_container_width=True)

        if submitted:
            fig, axes = plt.subplots(2, 2, figsize=(15, 9))
            fig.patch.set_facecolor("white")

            line_data = plot_data[[line_x, line_y]].dropna().sort_values(line_x)
            if len(line_data):
                axes[0, 0].plot(line_data[line_x], line_data[line_y], color=CHART_COLORS[0], linewidth=2)
                style_axis(axes[0, 0], f"{line_y} across {line_x}", line_x, line_y)
            else:
                axes[0, 0].set_visible(False)

            scatter_data = plot_data[[scatter_x, scatter_y]].dropna()
            if len(scatter_data):
                axes[0, 1].scatter(
                    scatter_data[scatter_x], scatter_data[scatter_y],
                    alpha=.55, s=24, color=CHART_COLORS[1], edgecolors="white", linewidths=.3,
                )
                style_axis(axes[0, 1], f"{scatter_x} vs {scatter_y}", scatter_x, scatter_y)
            else:
                axes[0, 1].set_visible(False)

            if bar_x:
                bar_data = data.groupby(bar_x, observed=True)[bar_y].mean().dropna().nlargest(12).sort_values()
                axes[1, 0].barh(bar_data.index.astype(str), bar_data.values, color=CHART_COLORS[2])
                style_axis(axes[1, 0], f"Average {bar_y} by {bar_x}", f"Average {bar_y}", None)
            else:
                axes[1, 0].set_visible(False)

            if box_x:
                box_data = plot_data[[box_x, box_y]].dropna()
                top_groups = data[box_x].value_counts().head(10).index
                box_data = box_data[box_data[box_x].isin(top_groups)]
                labels = []
                groups = []
                for category in top_groups:
                    vals = box_data.loc[box_data[box_x] == category, box_y].dropna().values
                    if len(vals):
                        labels.append(str(category))
                        groups.append(vals)
                if groups:
                    axes[1, 1].boxplot(
                        groups, patch_artist=True,
                        boxprops={"facecolor": "#DCE6FF", "edgecolor": CHART_COLORS[0]},
                        medianprops={"color": CHART_COLORS[1], "linewidth": 2},
                    )
                    axes[1, 1].set_xticks(range(1, len(labels) + 1))
                    axes[1, 1].set_xticklabels(labels, rotation=35, ha="right")
                    style_axis(axes[1, 1], f"{box_y} by {box_x}", None, box_y)
                else:
                    axes[1, 1].set_visible(False)
            else:
                axes[1, 1].set_visible(False)

            show_figure(fig)

    # -----------------------------------------------------
    # MULTIVARIATE
    # -----------------------------------------------------
    elif page == "Multivariate Analysis":
        hero(
            "03 / MULTI-VARIABLE EXPLORATION",
            "Multivariate analysis",
            "Reveal broader patterns and correlations across several numeric variables.",
        )
        show_dataset_overview(data)

        if len(numeric_columns) < 2:
            st.warning("At least two numeric columns are required for multivariate analysis.")
            st.stop()

        st.markdown("### Configure your visualizations")
        with st.form("multivariate_form"):
            pairplot_cols = st.multiselect(
                "Pairplot · Select numeric variables",
                numeric_columns,
                default=numeric_columns[:min(3, len(numeric_columns))],
                help="A maximum of four variables will be plotted to keep the chart readable.",
            )
            heatmap_cols = st.multiselect(
                "Correlation heatmap · Select numeric variables",
                numeric_columns,
                default=numeric_columns[:min(8, len(numeric_columns))],
            )
            submitted = st.form_submit_button("Generate analysis", use_container_width=True)

        if submitted:
            if pairplot_cols:
                st.markdown("### Pairplot")
                selected_cols = pairplot_cols[:4]
                if len(pairplot_cols) > 4:
                    st.info("For readability, only the first four selected variables are included in the pairplot.")
                pair_data = data[selected_cols].apply(pd.to_numeric, errors="coerce").dropna()
                pair_data = pair_data.sample(n=min(1000, len(pair_data)), random_state=42) if len(pair_data) else pair_data
                if len(pair_data) >= 2:
                    pair_fig = sns.pairplot(
                        pair_data,
                        diag_kind="hist",
                        corner=True,
                        plot_kws={"alpha": .55, "s": 20, "color": CHART_COLORS[0]},
                        diag_kws={"color": CHART_COLORS[1]},
                    )
                    pair_fig.fig.suptitle("Relationships between selected variables", y=1.02, fontsize=15, fontweight="bold")
                    st.pyplot(pair_fig.figure, use_container_width=True)
                    plt.close(pair_fig.figure)
                else:
                    st.warning("Not enough complete numeric rows to create a pairplot.")
            else:
                st.info("Select at least two variables to create a pairplot.")

            if len(heatmap_cols) >= 2:
                st.markdown("### Correlation heatmap")
                corr = data[heatmap_cols].corr(numeric_only=True)
                fig, ax = plt.subplots(figsize=(max(8, len(heatmap_cols) * 1.05), max(6, len(heatmap_cols) * .8)))
                sns.heatmap(
                    corr,
                    annot=True,
                    cmap="vlag",
                    center=0,
                    vmin=-1,
                    vmax=1,
                    fmt=".2f",
                    linewidths=.6,
                    linecolor="white",
                    square=True,
                    cbar_kws={"shrink": .8, "label": "Correlation"},
                    ax=ax,
                )
                ax.set_title("Correlation matrix", fontsize=14, fontweight="bold", color="#17233B", pad=16)
                show_figure(fig)
                st.caption("Correlation measures the strength and direction of a linear relationship. It does not prove causation.")
            else:
                st.info("Select at least two variables to create a correlation heatmap.")

    st.markdown("---")
    st.caption("INSIGHT STUDIO  •  Exploratory data analysis workspace")
