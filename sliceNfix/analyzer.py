import ast
import builtins

def analyze (path):
    # The error (or potential errored) code file
    with open(path, 'r') as f:
        text_from_file = f.read()

    tree = ast.parse(text_from_file)  # Tree built where every piece of a tree is a node
    MUTATORS = {'append', 'extend', 'insert', 'setdefault', 'replace', 'remove', 'update', 'pop', 'add'}

    # Collecting function names before main loop
    function_names = {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    skip = function_names | set(dir(builtins))

    # Storing all the operations per line (kinda like summary)
    info = {}
    control = {}

    # Visiting each node to only pick the necessary parts from the tree
    for node in ast.walk(tree):

        # Runs when the node is a leaf (the deepest part of tree)
        if isinstance(node, ast.Name):
            line = node.lineno
            if node.id in skip:
                continue
            # print(node.id , node.lineno, type(node.ctx).__name__)
            if line not in info.keys():
                info[line] = {'writes': set(), 'reads': set()}
            if type(node.ctx).__name__ == 'Store':
                info[line]['writes'].add(node.id)
            elif type(node.ctx).__name__ == 'Load':
                info[line]['reads'].add(node.id)

        # Any time the node encounters a call (for instance a function call)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr in MUTATORS and isinstance(node.func.value, ast.Name):
                line = node.lineno
                if line not in info.keys():
                    info[line] = {'writes': set(), 'reads': set()}
                info[line]['writes'].add(node.func.value.id)

        # Parameter in def line and this accounts for those parameters only at the def line
        if isinstance(node, ast.arg):
            line = node.lineno
            if line not in info.keys():
                info[line] = {'writes': set(), 'reads': set()}
            info[line]['writes'].add(node.arg)

        if isinstance(node, (ast.If, ast.For, ast.While)):
            for stmt in node.body + node.orelse:
                for l in range(stmt.lineno, stmt.end_lineno + 1):
                    control[l] = node.lineno

    # print(ast.dump(tree, indent=2)) # nested structure presenting how code is built

    # prints the dictionary sorted by line number (ast.walk is not sorted)
    for line in sorted(info):
        print(line, info[line])

    return info, control # Dictionary built from the tree


if __name__ == '__main__':
    path = 'examples/buggytrial1.py'
    analyzer_dict, control = analyze(path) # returns a tuple
    for line, rw in sorted (analyzer_dict.items()):
        print(line, rw)

    print(control)

# import json

# with open('analyzer.json', 'w') as f:
#     json.dump(info, f, indent=2, default=list)