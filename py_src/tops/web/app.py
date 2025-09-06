from flask import Flask, request, jsonify

from ..engine.pattern import Pattern
from ..engine.linear_matcher import LinearMatcher

app = Flask(__name__)

@app.route("/match")
def match():
    """
    Performs a TOPS pattern match.
    Requires 'pattern' and 'target' TOPS strings as query parameters.

    Example:
    /match?pattern=test_pat&target=NEEC
    """
    pattern_string = request.args.get('pattern')
    target_string = request.args.get('target')

    if not pattern_string or not target_string:
        return jsonify({"error": "Missing 'pattern' or 'target' query parameter."}), 400

    pattern = Pattern(pattern_string)
    target = Pattern(target_string)

    matcher = LinearMatcher(pattern, target)
    match_found = matcher.matches()

    if match_found:
        result = {
            "match_found": True,
            "correspondence": pattern.get_matches()
        }
    else:
        result = {
            "match_found": False
        }

    return jsonify(result)

if __name__ == "__main__":
    # Note: For development only. Use a proper WSGI server for production.
    app.run(debug=True)
