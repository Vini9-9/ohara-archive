import streamlit as st
import pandas as pd

# Configure the page
st.set_page_config(
    page_title="Links do Time de Futsal",
    page_icon="⚽",
    layout="wide"
)

# App title
st.title("⚽ Organizador de Links do Time de Futsal")
st.markdown("Mantenha todos os links importantes do seu time em um só lugar!")

# Initialize session state for storing links
if 'links_data' not in st.session_state:
    st.session_state.links_data = pd.DataFrame({
        'Category': ['Treinamento', 'Treinamento', 'Agenda', 'Jogos'],
        'Name': ['Forms treino','Forms diário', 'Agenda do Campeonato', 'Vídeos do nosso Jogo'],
        'URL': [
            'https://forms.gle/WYc6e9ZeHopaFyMa7',
            'https://forms.gle/AmmQKHtNhzuQt1n39',
            'https://drive.google.com/file/d/1qiMkdzhRFn9u1njPhMZcdfdG2DF69XkK/view?usp=drivesdk',
            'https://drive.google.com/drive/folders/1lZN1c5D8rMX_x8A7MoHNCbh4S3_me--8',
        ],
        'Description': [
            'Formulário para registro de treinos/jogos',
            'Formulário para registro diário',
            'Jogos campeonato estadual 2026',
            'Drive do time'
        ]
    })

# Sidebar for adding new links
with st.sidebar:
    st.header("➕ Adicionar Novo Link")

    with st.form("add_link_form"):
        new_category = st.selectbox(
            "Categoria",
            ["Agenda", "Treinamento", "Jogos", "Outros"],
            help="Escolha a categoria do link"
        )

        new_name = st.text_input("Nome do Link", placeholder="ex.: Agenda de Jogos")
        new_url = st.text_input("URL", placeholder="https://exemplo.com")
        new_description = st.text_area("Descrição", placeholder="Breve descrição do link")

        submitted = st.form_submit_button("Adicionar Link", type="primary")

        if submitted and new_name and new_url:
            # Add new link to the dataframe
            new_row = pd.DataFrame({
                'Category': [new_category],
                'Name': [new_name],
                'URL': [new_url],
                'Description': [new_description]
            })
            st.session_state.links_data = pd.concat([st.session_state.links_data, new_row], ignore_index=True)
            st.success("Link adicionado com sucesso!")
            st.rerun()

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.header("📋 Links do Time")

    # Filter by category
    categories = ['Todos'] + sorted(st.session_state.links_data['Category'].unique().tolist())
    selected_category = st.selectbox("Filtrar por Categoria", categories)

    # Filter the dataframe
    if selected_category == 'Todos':
        filtered_data = st.session_state.links_data
    else:
        filtered_data = st.session_state.links_data[st.session_state.links_data['Category'] == selected_category]

    # Display links in an editable dataframe
    if not filtered_data.empty:
        edited_data = st.data_editor(
            filtered_data,
            column_config={
                "URL": st.column_config.LinkColumn(
                    "Link",
                    help="Clique para abrir o link",
                    display_text="🔗 Abrir"
                ),
                "Category": st.column_config.SelectboxColumn(
                    "Categoria",
                    options=["Agenda", "Treinamento", "Jogos", "Outros"]
                ),
                "Name": st.column_config.TextColumn(
                    "Nome",
                    help="Nome do link"
                ),
                "Description": st.column_config.TextColumn(
                    "Descrição",
                    help="Breve descrição"
                )
            },
            hide_index=True,
            use_container_width=True,
            num_rows="dynamic"
        )

        # Update session state with edited data
        if not edited_data.equals(filtered_data):
            # Update the main dataframe with changes
            if selected_category == 'Todos':
                st.session_state.links_data = edited_data
            else:
                # More complex update needed when filtering
                mask = st.session_state.links_data['Category'] == selected_category
                st.session_state.links_data.loc[mask] = edited_data.values
    else:
        st.info("Nenhum link encontrado para a categoria selecionada. Adicione links na barra lateral!")

with col2:
    st.header("📊 Estatísticas Rápidas")

    # Display statistics
    total_links = len(st.session_state.links_data)
    categories_count = st.session_state.links_data['Category'].nunique()

    st.metric("Total de Links", total_links)
    st.metric("Categorias", categories_count)

    # Category breakdown
    st.subheader("Links por Categoria")
    category_counts = st.session_state.links_data['Category'].value_counts()

    for category, count in category_counts.items():
        st.write(f"**{category}:** {count}")

# Quick access buttons section
st.header("🚀 Acesso Rápido")
st.markdown("Clique nestes botões para abrir rapidamente os links importantes do time:")

# Create columns for quick access buttons
cols = st.columns(4)

# Get the most important links (first 4)
quick_links = st.session_state.links_data.head(4)

for idx, (_, link) in enumerate(quick_links.iterrows()):
    with cols[idx % 4]:
        st.link_button(
            label=link['Name'],
            url=link['URL'],
            help=link['Description'],
            use_container_width=True
        )

# Export functionality
st.header("💾 Exportar Links")
col1, col2 = st.columns(2)

with col1:
    # Download as CSV
    csv_data = st.session_state.links_data.to_csv(index=False)
    st.download_button(
        label="📥 Baixar como CSV",
        data=csv_data,
        file_name="links_time_futsal.csv",
        mime="text/csv"
    )

with col2:
    # Clear all data button
    if st.button("🗑️ Limpar Todos os Links", type="secondary"):
        if st.checkbox("Confirmo que desejo excluir todos os links"):
            st.session_state.links_data = pd.DataFrame(columns=['Category', 'Name', 'URL', 'Description'])
            st.success("Todos os links foram removidos!")
            st.rerun()

# Footer
st.markdown("---")
st.markdown("*Construído com ❤️ usando Streamlit para o seu time de futsal*")