import streamlit as st
from story_generator import generate_story
from summary_generator import generate_summary
from narrative_extractor import extract_narrative
from transformation_engine import transorm_story_narrative

st.set_page_config(page_title="Story Transformer", page_icon="📚", layout="wide")

st.title("📚 Story Transformer")
st.markdown("Transform any story into a new genre, setting, and style!")

# Sidebar for transformation settings
st.sidebar.header("🎭 Transformation Settings")

with st.sidebar:
    tone = st.selectbox("Tone", ["Exciting and adventurous", "Dark and mysterious", "Light and humorous", "Romantic", "Dramatic"])
    target_genre = st.selectbox("Target Genre", ["Sci-Fi", "Fantasy", "Mystery", "Romance", "Horror", "Western", "Historical Fiction"])
    target_setting = st.text_input("Target Setting", value="Space Station")
    
    st.subheader("Themes")
    theme_options = ["Adventure", "Courage", "Innovation", "Love", "Betrayal", "Redemption", "Justice", "Freedom", "Family", "Friendship"]
    dominant_themes = st.multiselect("Select Themes", theme_options, default=["Adventure", "Courage"])
    
    ending_type = st.selectbox("Ending Type", ["preserve_original", "happy_ending", "tragic_ending", "open_ending"])

# Main content area
col1, col2 = st.columns([1, 1])

with col1:
    st.header("📖 Input Story")
    story_name = st.text_input("Enter the story name:", placeholder="e.g., Romeo and Juliet, The Great Gatsby...")
    
    if st.button("🚀 Transform Story", type="primary"):
        if story_name:
            with st.spinner("Generating story summary..."):
                try:
                    story_summary = generate_summary(story_name)
                    st.success("Story summary created successfully!")
                    
                    with st.spinner("Extracting narrative structure..."):
                        narrative = extract_narrative(story_summary)
                        st.success("Narrative extracted!")
                        
                        user_dict = {
                            "tone": tone,
                            "target_genre": target_genre,
                            "target_setting": target_setting,
                            "dominant_themes": dominant_themes,
                            "ending_type": ending_type
                        }
                        
                        with st.spinner("Transforming story..."):
                            transform_narrative = transorm_story_narrative(narrative, user_dict)
                            
                            with st.spinner("Generating final story..."):
                                story = generate_story(transform_narrative)
                                
                                # Store results in session state
                                st.session_state.transformed_story = story
                                st.success("Story transformation complete!")
                                
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        else:
            st.warning("Please enter a story name!")

with col2:
    st.header("✨ Transformed Story")
    
    if hasattr(st.session_state, 'transformed_story'):
        story = st.session_state.transformed_story
        
        st.subheader("📝 Title")
        st.write(f"**{story.title}**")
        
        st.subheader("👥 Characters")
        for char in story.characters:
            st.write(f"• {char}")
        
        st.subheader("📚 Plot")
        st.write(story.plot)
        
        if hasattr(story, 'themes') and story.themes:
            st.subheader("🎭 Themes")
            for theme in story.themes:
                st.write(f"• {theme}")
        
        if hasattr(story, 'emotional_essence') and story.emotional_essence:
            st.subheader("💫 Emotional Essence")
            st.write(story.emotional_essence)
    else:
        st.info("Enter a story name and click 'Transform Story' to see results here!")

# Footer
st.markdown("---")
st.markdown("*Transform classic stories into new worlds and genres with AI!*")