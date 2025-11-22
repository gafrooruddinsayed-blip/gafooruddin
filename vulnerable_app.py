#vulnerable_app.py
from flask import Flask, request, render_template_string

app = Flask(__name__)

# intentionally unsafe: using render_template_string with raw user input
TEMPLATE = """
<!doctype html>
<html>
  <head><title>Vulnerable search</title></head>
  <body>
    <h1>Search results for: {{ query }}</h1>
    <div id="results">
      <!-- Imagine results are rendered here -->
      <p>No results found for "{{ query }}"</p>
    </div>
    <form method="get">
      <input name="q" value="{{ query }}" />
      <button>Search</button>
    </form>
  </body>
</html>
"""

@app.route('/')
def index():
    # take user input directly from query string
    q = request.args.get('q', '')
    # render_template_string will not autoescape if the input is passed as already-safe string
    # here we intentionally pass user content directly into template to illustrate the risk.
    return render_template_string(TEMPLATE, query=q)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
