def cyk_parse(grammar, string):

    n = len(string)

    table = [[[] for _ in range(n)] for _ in range(n)]

    # Fill diagonal

    for i in range(n):

        char = string[i]

        for variable, productions in grammar.items():

            for p in productions:

                if p == char:
                    table[i][i].append(variable)

    # Fill upper triangle

    for length in range(2, n + 1):

        for i in range(n - length + 1):

            j = i + length - 1

            for k in range(i, j):

                left = table[i][k]
                right = table[k + 1][j]

                for variable, productions in grammar.items():

                    for p in productions:

                        if len(p) == 2:

                            if p[0] in left and p[1] in right:

                                if variable not in table[i][j]:
                                    table[i][j].append(variable)

    accepted = 'S' in table[0][n - 1]

    return accepted, table