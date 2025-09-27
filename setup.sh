mkdir -p ~/.streamlit/

echo "\
[server]\n\
port = $POST\n\
enableCORs = false\n\
headless = true\n\
\n\

">~/.streamlit/config.toml