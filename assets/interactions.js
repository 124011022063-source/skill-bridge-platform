// SkillBridge AI front-end enhancement hook.
// Streamlit owns the application state and interactions; this file is kept
// for future client-side enhancements without changing the Python workflow.
document.addEventListener("DOMContentLoaded", () => {
  document.documentElement.dataset.skillbridge = "ready";
});
