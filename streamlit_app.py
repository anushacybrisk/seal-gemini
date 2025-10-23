"""
Streamlit Web Application for Seal Inspection
Upload an image and get instant seal inspection results
"""
import streamlit as st
import os
import json
from PIL import Image
import io
from dotenv import load_dotenv
from seal_inspection_pipeline import analyze_image_with_gemini, create_few_shot_prompt

# Load environment variables from .env file
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Seal Inspection System",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .status-secured {
        background-color: #d4edda;
        border: 2px solid #28a745;
        border-radius: 5px;
        padding: 10px;
        color: #155724;
        font-weight: bold;
    }
    .status-not-secured {
        background-color: #f8d7da;
        border: 2px solid #dc3545;
        border-radius: 5px;
        padding: 10px;
        color: #721c24;
        font-weight: bold;
    }
    .status-no-seal {
        background-color: #fff3cd;
        border: 2px solid #ffc107;
        border-radius: 5px;
        padding: 10px;
        color: #856404;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

def check_api_key():
    """Check if API key is configured"""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        st.error("⚠️ GEMINI_API_KEY not set!")
        st.info("Set it in your environment: `set GEMINI_API_KEY=your-api-key`")
        st.stop()
    return True

def display_result_summary(result):
    """Display result summary with color coding"""
    if not result.get('seal_detected', False):
        st.markdown('<div class="status-no-seal">❌ NO SEAL FOUND</div>', unsafe_allow_html=True)
        return
    
    final_result = result.get('final_result', '')
    
    if final_result == 'connection proper':
        st.markdown('<div class="status-secured">✅ SEAL SECURED - Connection Proper</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="status-not-secured">⚠️ SEAL NOT SECURED - Connection Not Proper</div>', unsafe_allow_html=True)

def display_components(result):
    """Display detected components"""
    components = result.get('components_detected', {})
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if components.get('black_seal_box'):
            st.success("🔲 Black Seal Box")
        else:
            st.error("🔲 Black Seal Box")
    
    with col2:
        if components.get('tarpaulin'):
            st.success("🟨 Tarpaulin")
        else:
            st.error("🟨 Tarpaulin")
    
    with col3:
        if components.get('rope'):
            st.success("🔵 Rope")
        else:
            st.error("🔵 Rope")
    
    with col4:
        if components.get('nut'):
            st.success("⚙️ Nut")
        else:
            st.error("⚙️ Nut")

def display_connection_checks(result):
    """Display connection validation details"""
    connection_checks = result.get('connection_checks', {})
    
    for check_name, check_data in connection_checks.items():
        if check_data.get('result') == 'not_applicable':
            continue
        
        confidence = check_data.get('confidence', 0)
        check_result = check_data.get('result', 'fail')
        reason = check_data.get('reason', '')
        
        # Format check name
        display_name = check_name.replace('_', ' ').title()
        
        # Color code based on result
        if check_result == 'pass':
            st.success(f"✅ {display_name}")
        else:
            st.error(f"❌ {display_name}")
        
        st.write(f"**Confidence:** {confidence:.2f}")
        st.write(f"**Reason:** {reason}")
        st.divider()

def main():
    # Check API key
    check_api_key()
    
    # Header
    st.markdown('<div class="main-header">🔒 Seal Inspection System</div>', unsafe_allow_html=True)
    st.markdown("Upload an image to analyze seal integrity and connections")
    
    # Sidebar
    with st.sidebar:
        st.header("ℹ️ About")
        st.write("""
        This system analyzes container seal images using AI to determine:
        - Seal presence
        - Wire status (flared/intact)
        - Component connections
        - Overall security status
        """)
        
        st.header("📋 Case Types")
        st.write("""
        **Case 0:** Seal detection
        
        **Case 1:** Component connections
        - Tarpaulin (yellow)
        - Rope (blue)
        - Nut (steel/rusty)
        
        **Case 2:** Two-nut configuration
        """)
        
        st.header("⚙️ Settings")
        model_choice = st.selectbox(
            "Model",
            ["gemini-2.5-flash", "gemini-2.5-flash-lite", "gemini-2.5-pro", "gemini-2.0-flash", "gemini-flash-latest"],
            index=0,
            help="Flash is fast and cost-effective, Flash-Lite is fastest, Pro is most accurate"
        )
        
        show_json = st.checkbox("Show Full JSON", value=False)
        show_prompt = st.checkbox("Show Few-Shot Prompt", value=False)
    
    # Main content
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📤 Upload Image")
        uploaded_file = st.file_uploader(
            "Choose a seal image...",
            type=['jpg', 'jpeg', 'png'],
            help="Upload a clear image of the container seal"
        )
        
        if uploaded_file is not None:
            # Display uploaded image
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_container_width=True)
            
            # Save temporarily
            temp_path = "temp_upload.jpg"
            image.save(temp_path)
    
    with col2:
        st.subheader("📊 Analysis Results")
        
        if uploaded_file is not None:
            with st.spinner("🔍 Analyzing image..."):
                try:
                    # Analyze image
                    result = analyze_image_with_gemini(temp_path, model_name=model_choice)
                    
                    if result:
                        # Display summary
                        display_result_summary(result)
                        
                        st.divider()
                        
                        # Basic info
                        if result.get('seal_detected'):
                            col_a, col_b, col_c = st.columns(3)
                            
                            with col_a:
                                st.metric("Wire Status", result.get('wire_status', 'N/A').upper())
                            
                            with col_b:
                                st.metric("Case Type", result.get('case_detected', 'N/A').upper())
                            
                            with col_c:
                                confidence = result.get('connection_summary', {}).get('total_confidence', 0)
                                st.metric("Confidence", f"{confidence:.2f}")
                            
                            st.divider()
                            
                            # Components
                            st.subheader("🔍 Detected Components")
                            display_components(result)
                            
                            st.divider()
                            
                            # Connection summary
                            st.subheader("🔗 Connection Summary")
                            conn_summary = result.get('connection_summary', {})
                            
                            detected = conn_summary.get('connections_detected', [])
                            missing = conn_summary.get('connections_missing', [])
                            
                            if detected:
                                st.success(f"**Connected:** {', '.join(detected)}")
                            else:
                                st.warning("**Connected:** None")
                            
                            if missing:
                                st.error(f"**Missing:** {', '.join(missing)}")
                            else:
                                st.success("**Missing:** None")
                        
                        # Clean up temp file
                        if os.path.exists(temp_path):
                            os.remove(temp_path)
                    
                    else:
                        st.error("❌ Analysis failed. Please try again.")
                
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    if os.path.exists(temp_path):
                        os.remove(temp_path)
        else:
            st.info("👆 Upload an image to start analysis")
    
    # Detailed results section
    if uploaded_file is not None and 'result' in locals() and result:
        st.divider()
        
        # Tabs for detailed info
        tab1, tab2, tab3 = st.tabs(["📋 Connection Details", "📄 JSON Output", "💡 Few-Shot Prompt"])
        
        with tab1:
            if result.get('seal_detected'):
                st.subheader("Connection Validation Details")
                display_connection_checks(result)
            else:
                st.info("No seal detected - no connection checks performed")
        
        with tab2:
            st.subheader("Complete JSON Response")
            st.json(result)
            
            # Download button
            json_str = json.dumps(result, indent=2)
            st.download_button(
                label="📥 Download JSON",
                data=json_str,
                file_name="seal_inspection_result.json",
                mime="application/json"
            )
        
        with tab3:
            st.subheader("Few-Shot Prompt Used")
            st.info("This is the prompt sent to Gemini API with example cases for few-shot learning")
            prompt = create_few_shot_prompt()
            st.text_area("Prompt", prompt, height=400)

if __name__ == "__main__":
    main()
