"""Uploader icon assets and CSS for the Streamlit CSV dropzone."""

from urllib.parse import quote

UPLOADER_CLOUD_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" '
    'stroke="#8b9db2" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M6.5 19h11a4.5 4.5 0 0 0 .9-8.9A6 6 0 0 0 6.7 8.4 4.2 4.2 0 0 0 6.5 19z"/>'
    '<path d="M12 15.5v-5"/>'
    '<path d="M9.5 12.5L12 10l2.5 2.5"/>'
    '</svg>'
)

UPLOADER_CLOUD_DATA_URI = f"data:image/svg+xml,{quote(UPLOADER_CLOUD_SVG)}"


def uploader_icon_css() -> str:
    """Return CSS that renders the custom cloud SVG and layout in the Streamlit file uploader."""
    return f"""
[data-testid="stFileUploader"] section {{
  display:flex!important;
  flex-direction:row!important;
  align-items:center!important;
  justify-content:space-between!important;
}}
[data-testid="stFileUploaderDropzoneInstructions"] svg,
[data-testid="stFileUploaderDropzoneInstructions"] [data-testid="stIconMaterial"],
[data-testid="stFileUploader"] section button svg,
[data-testid="stFileUploader"] section button [data-testid="stIconMaterial"] {{
  display:none!important;
}}
[data-testid="stFileUploaderDropzoneInstructions"] {{
  order:1!important;
  display:flex!important;
  flex-direction:column!important;
  align-items:center!important;
  justify-content:center!important;
  text-align:center!important;
  gap:6px!important;
  margin:0 auto!important;
}}
[data-testid="stFileUploaderDropzoneInstructions"]::before {{
  content:""!important;
  display:block!important;
  width:44px!important;
  height:44px!important;
  background:url("{UPLOADER_CLOUD_DATA_URI}") center/contain no-repeat!important;
  animation:lh-cloud-float 3.5s ease-in-out infinite;
  filter:drop-shadow(0 6px 6px rgba(16,71,131,.12));
}}
[data-testid="stFileUploader"] section button,
[data-testid="stFileUploader"] section > span:has(button) {{
  order:2!important;
  flex-shrink:0!important;
}}
[data-testid="stFileUploader"] section button,
[data-testid="stFileUploader"] section button p,
[data-testid="stFileUploader"] section button span,
[data-testid="stFileUploader"] section button div {{
  color:#ffffff!important;
}}
@media(prefers-reduced-motion:reduce) {{
  [data-testid="stFileUploaderDropzoneInstructions"]::before {{
    animation:none!important;
  }}
}}
"""
