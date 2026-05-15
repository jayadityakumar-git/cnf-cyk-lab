def parse_grammar(grammar_text):

    grammar = {}

    lines = grammar_text.strip().split('\n')

    for line in lines:

        left, right = line.split('->')

        left = left.strip()

        productions = right.split('|')

        grammar[left] = [p.strip() for p in productions]

    return grammar