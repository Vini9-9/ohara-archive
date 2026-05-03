import streamlit as st
import pandas as pd

# Configure the page
st.set_page_config(
    page_title="Futsal Team Links",
    page_icon="⚽",
    layout="wide"
)

# App title
st.title("⚽ Futsal Team Link Organizer")
st.markdown("Keep all your team's important links in one place!")

# Initialize session state for storing links
if 'links_data' not in st.session_state:
    st.session_state.links_data = pd.DataFrame({
        'Category': ['Schedule', 'Training', 'Communication', 'Equipment'],
        'Name': ['League Schedule', 'Training Videos', 'Team WhatsApp', 'Jersey Store'],
        'URL': [
            'https://example.com/schedule',
            'https://youtube.com/futsal-training',
            'https://chat.whatsapp.com/team',
            'https://store.com/jerseys'
        ],
        'Description': [
            'Official league match schedule',
            'Skill development videos',
            'Team group chat',
            'Official team merchandise'
        ]
    })

# Sidebar for adding new links
with st.sidebar:
    st.header("➕ Add New Link")

    with st.form("add_link_form"):
        new_category = st.selectbox(
            "Category",
            ["Schedule", "Training", "Communication", "Equipment", "Social Media", "Other"],
            help="Choose the category for your link"
        )

        new_name = st.text_input("Link Name", placeholder="e.g., Match Schedule")
        new_url = st.text_input("URL", placeholder="https://example.com")
        new_description = st.text_area("Description", placeholder="Brief description of the link")

        submitted = st.form_submit_button("Add Link", type="primary")

        if submitted and new_name and new_url:
            # Add new link to the dataframe
            new_row = pd.DataFrame({
                'Category': [new_category],
                'Name': [new_name],
                'URL': [new_url],
                'Description': [new_description]
            })
            st.session_state.links_data = pd.concat([st.session_state.links_data, new_row], ignore_index=True)
            st.success("Link added successfully!")
            st.rerun()

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.header("📋 Team Links")

    # Filter by category
    categories = ['All'] + sorted(st.session_state.links_data['Category'].unique().tolist())
    selected_category = st.selectbox("Filter by Category", categories)

    # Filter the dataframe
    if selected_category == 'All':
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
                    help="Click to open the link",
                    display_text="🔗 Open"
                ),
                "Category": st.column_config.SelectboxColumn(
                    "Category",
                    options=["Schedule", "Training", "Communication", "Equipment", "Social Media", "Other"]
                ),
                "Name": st.column_config.TextColumn(
                    "Name",
                    help="Name of the link"
                ),
                "Description": st.column_config.TextColumn(
                    "Description",
                    help="Brief description"
                )
            },
            hide_index=True,
            use_container_width=True,
            num_rows="dynamic"
        )

        # Update session state with edited data
        if not edited_data.equals(filtered_data):
            # Update the main dataframe with changes
            if selected_category == 'All':
                st.session_state.links_data = edited_data
            else:
                # More complex update needed when filtering
                mask = st.session_state.links_data['Category'] == selected_category
                st.session_state.links_data.loc[mask] = edited_data.values
    else:
        st.info("No links found for the selected category. Add some links using the sidebar!")

with col2:
    st.header("📊 Quick Stats")

    # Display statistics
    total_links = len(st.session_state.links_data)
    categories_count = st.session_state.links_data['Category'].nunique()

    st.metric("Total Links", total_links)
    st.metric("Categories", categories_count)

    # Category breakdown
    st.subheader("Links by Category")
    category_counts = st.session_state.links_data['Category'].value_counts()

    for category, count in category_counts.items():
        st.write(f"**{category}:** {count}")

# Quick access buttons section
st.header("🚀 Quick Access")
st.markdown("Click these buttons to quickly open important team links:")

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
st.header("💾 Export Links")
col1, col2 = st.columns(2)

with col1:
    # Download as CSV
    csv_data = st.session_state.links_data.to_csv(index=False)
    st.download_button(
        label="📥 Download as CSV",
        data=csv_data,
        file_name="futsal_team_links.csv",
        mime="text/csv"
    )

with col2:
    # Clear all data button
    if st.button("🗑️ Clear All Links", type="secondary"):
        if st.checkbox("I confirm I want to delete all links"):
            st.session_state.links_data = pd.DataFrame(columns=['Category', 'Name', 'URL', 'Description'])
            st.success("All links cleared!")
            st.rerun()

# Footer
st.markdown("---")
st.markdown("*Built with ❤️ using Streamlit for your futsal team*")