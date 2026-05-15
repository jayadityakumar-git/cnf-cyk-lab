from flask import Flask, render_template, request, jsonify
from algorithms.parser import parse_grammar
from algorithms.cyk import cyk_parse

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():

    data = request.get_json()

    grammar = data['grammar']
    string = data['string']

    parsed = parse_grammar(grammar)

    accepted, table = cyk_parse(parsed, string)

    steps = [

        "1. Add new start symbol",

        "2. Remove epsilon productions",

        "3. Remove unit productions",

        "4. Remove useless symbols",

        "5. Convert long productions",

        "6. Convert grammar into strict CNF"

    ]

    trace = [

        f"Input string: {string}",

        "Step 1: Filled diagonal using terminal productions.",

        "Step 2: Combined variables using grammar rules."

    ]

    if accepted:
        trace.append("Final Result: String ACCEPTED by grammar.")
    else:
        trace.append("Final Result: String REJECTED by grammar.")

    result = {

        "grammar": parsed,
        "string": string,
        "accepted": accepted,
        "table": table,
        "steps": steps,
        "trace": trace

    }

    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True)