# from tracert import tracer
from sliceNfix.analyzer import analyze

import json

def adapt(her_events):
    return [{
        'event': e['event_type'],
        'line_no': e['line'],
        'function': e['function'],
        'locals': e['state'],
    } for e in her_events]

def build_graph(trace, tree_info, control):

    # data structures used in the graph construction
    last_writer = {}
    edges = []
    call_sites = []
    prev = None
    last_run = {}

    for i, steps in enumerate(trace):
        event = steps['event']
        function = steps['function']
        line = steps['line_no']
        rw = tree_info.get(line, {'writes': set(), 'reads': set()})

        # Data links: each read points back to the step that wrote it
        if event == 'line':
            for var in rw['reads']:
                if (function, var) in last_writer:
                    edges.append((i, last_writer[(function, var)], var))
            for var in rw['writes']:
                last_writer[(function, var)] = i

            # Control link: this line ranonly because of its if or loop header
            if line in control:
                h = control[line]
                if (function, h) in last_run:
                    edges.append((i, last_run[(function, h)], 'control'))

            last_run[(function, line)] = i

        # Call link: parameters come from caller's line
        elif event == 'call':
            call_sites.append(prev)
            if prev is not None:
                edges.append((i, prev, 'args'))
            for var in rw['writes']:
                last_writer[(function, var)] = i

        # Return link: the caller gets the function's result
        elif event == 'return':
            site = call_sites.pop() if call_sites else None
            if site is not None and prev is not None:
                edges.append((site, prev, 'return'))

        if event in ('line', 'call'):
            prev = i
    return edges


if __name__ == '__main__':
    path = 'examples/buggytrial1.py'
    # trace = tracer(path)
    tree_info, control = analyze(path)

    # Printing the graph
    # for a, b, why in build_graph(trace, tree_info, control):
    #     print(f'line {trace[a]["line_no"]} <- line {trace[b]["line_no"]}  {why}')

