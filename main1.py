import streamlit as st
import pandas as pd
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from google import genai
import os

# --- PAGE SETUP ---
st.set_page_config(page_title="AI Resume Matcher & Ranker", page_icon="📄", layout="wide")
st.title("📄 AI-Powered Resume Matcher & Ranker")
st.subheader("Upload job descriptions and candidate resumes to find the perfect fit.")

# --- HELPERS: TEXT EXTRACTION ---
def extract_text_from_pdf(uploaded_file):
    """Extracts all text from an uploaded PDF file safely."""
    try:
        reader = PdfReader(uploaded_file)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text.strip()
    except Exception as e:
        return f"Error reading file: {str(e)}"

# --- SIDEBAR: INPUT & SETUP ---
st.sidebar.header("Step 1: Context Setup")
job_description = st.sidebar.text_area("Paste the Job Description (JD) here:", height=300)

# Optional Gemini API integration for deeper analysis
api_key = st.sidebar.text_input("Enter Gemini API Key (Optional for AI Insights):", type="password")

st.sidebar.markdown("---")
uploaded_resumes = st.file_uploader("Step 2: Upload Resumes (PDFs only)", type=["pdf"], accept_multiple_files=True)

# --- CORE LOGIC: PROCESSING & RANKING ---
if st.button("🚀 Analyze & Rank Resumes"):
    if not job_description:
        st.error("Please provide a Job Description first.")
    elif not uploaded_resumes:
        st.error("Please upload at least one resume.")
    else:
        with st.spinner("Processing resumes and running math logic..."):
            
            # 1. Parse all resumes
            parsed_resumes = []
            for resume in uploaded_resumes:
                text = extract_text_from_pdf(resume)
                parsed_resumes.append({"filename": resume.name, "text": text})
            
            # 2. Extract texts for algorithm
            documents = [job_description] + [r["text"] for r in parsed_resumes]
            
            # 3. Apply Vectorization (TF-IDF) & Calculate Cosine Similarity
            vectorizer = TfidfVectorizer(stop_words='english')
            tfidf_matrix = vectorizer.fit_transform(documents)
            
            # Compare JD (index 0) with all resumes (indices 1 to N)
            similarity_scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()
            
            # 4. Formulate the ranking dataframe
            results = []
            for idx, r in enumerate(parsed_resumes):
                match_percentage = round(float(similarity_scores[idx]) * 100, 2)
                results.append({
                    "Candidate File": r["filename"],
                    "Match Score": f"{match_percentage}%",
                    "score_num": match_percentage,
                    "raw_text": r["text"]
                })
            
            # Sort by highest score
            df_results = pd.DataFrame(results).sort_values(by="score_num", ascending=False)
            
            # Display Rankings Table
            st.success("Analysis Complete!")
            st.write("### 📊 Candidate Leaderboard")
            st.dataframe(
                df_results[["Candidate File", "Match Score"]], 
                use_container_width=True,
                hide_index=True
            )
            
            # --- PHASE 3: ADVANCED AI EXPLAINABILITY (IF API KEY PRESENT) ---
            if api_key:
                st.write("### 🤖 Generative AI Insights (Top Candidates)")
                client = genai.Client(api_key=api_key)
                
                # Analyze top 3 candidates to save API usage
                top_candidates = df_results.head(3).to_dict(orient="records")
                
                for candidate in top_candidates:
                    with st.expander(f"Review for {candidate['Candidate File']} ({candidate['Match Score']})"):
                        prompt = f"""
                        You are an expert technical recruiter. Analyze the following candidate's resume against the Job Description.
                        Provide a clear, brief, bulleted review highlighting:
                        1. Direct Skill Matches (Pros)
                        2. Critical Gaps/Missing Experience (Cons)
                        3. Final Recommendation (Hire / Review / Pass)
                        
                        JOB DESCRIPTION:
                        {job_description}
                        
                        RESUME:
                        {candidate['raw_text']}
                        """
                        try:
                            # Using the standard modern Gemini API endpoint via new SDK
                            response = client.models.generate_content(
                                model='gemini-2.5-flash',
                                contents=prompt,
                            )
                            st.markdown(response.text)
                        except Exception as ai_err:
                            st.error(f"Could not generate AI report: {ai_err}")