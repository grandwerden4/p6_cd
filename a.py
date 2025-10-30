import re

def parse_instruction(instr):
    m = re.match(r'(\w+)\s*=\s*(\w+)(?:\s*([\+\-\*/])\s*(\w+))?', instr)
    if m:
        target, arg1, op, arg2 = m.groups()
        return target, arg1, op, arg2
    else:
        return None


# Copy Propagation: Replace variables with their copies.
def copy_propagation(code):
    copy_map = {}
    optimized = []
    for instr in code:
        parsed = parse_instruction(instr)
        if not parsed:
            optimized.append(instr)
            continue
        target, arg1, op, arg2 = parsed

        if arg1 in copy_map:
            arg1 = copy_map[arg1]
        if arg2 and arg2 in copy_map:
            arg2 = copy_map[arg2]
        if op is None and re.match(r'^\w+$', arg1):
            copy_map[target] = arg1
        else:
            if target in copy_map:
                del copy_map[target]

        if op:
            new_instr = f"{target} = {arg1} {op} {arg2}"
        else:
            new_instr = f"{target} = {arg1}"
        optimized.append(new_instr)
    return optimized

def constant_propagation(code):
    const_map = {}
    optimized = []
    for instr in code:
        parsed = parse_instruction(instr)
        if not parsed:
            optimized.append(instr)
            continue
        target, arg1, op, arg2 = parsed

        if arg1.isdigit():
            const_map[arg1] = int(arg1)
        if arg2 and arg2.isdigit():
            const_map[arg2] = int(arg2)

        if op and arg1.isdigit() and arg2.isdigit():
            a1 = int(arg1)
            a2 = int(arg2)
            if op == '+':
                new_val = a1 + a2
            elif op == '-':
                new_val = a1 - a2
            elif op == '*':
                new_val = a1 * a2
            elif op == '/':
                new_val = a1 // a2 if a2 != 0 else 0
            else:
                new_val = 0
            new_instr = f"{target} = {new_val}"
        else:
            new_instr = instr

        optimized.append(new_instr)

    return optimized

def constant_folding(code):
    optimized = []
    for instr in code:
        parsed = parse_instruction(instr)
        if not parsed:
            optimized.append(instr)
            continue
        target, arg1, op, arg2 = parsed

        if op and arg1.isdigit() and arg2.isdigit():
            a1 = int(arg1)
            a2 = int(arg2)
            if op == '+':
                val = a1 + a2
            elif op == '-':
                val = a1 - a2
            elif op == '*':
                val = a1 * a2
            elif op == '/':
                val = a1 // a2 if a2 != 0 else 0
            else:
                val = 0
            new_instr = f"{target} = {val}"
        else:
            new_instr = instr
        optimized.append(new_instr)
    return optimized


def common_subexpression_elimination(code):
    expr_map = {}
    optimized = []
    for instr in code:
        parsed = parse_instruction(instr)
        if not parsed:
            optimized.append(instr)
            continue
        target, arg1, op, arg2 = parsed

        if op:
            expr = (op, arg1, arg2)
            if expr in expr_map:
                prev_var = expr_map[expr]
                new_instr = f"{target} = {prev_var}"
            else:
                expr_map[expr] = target
                new_instr = instr
        else:
            new_instr = instr
        optimized.append(new_instr)
    return optimized

def dead_code_elimination(code):
    used_vars = set()
    for instr in code:
        parsed = parse_instruction(instr)
        if not parsed:
            continue
        target, arg1, op, arg2 = parsed
        if op:
            used_vars.add(arg1)
            used_vars.add(arg2)
        else:
            if not arg1.isdigit():
                used_vars.add(arg1)

    optimized = []
    for instr in reversed(code):
        parsed = parse_instruction(instr)
        if not parsed:
            optimized.append(instr)
            continue
        target, arg1, op, arg2 = parsed
        if target in used_vars or target is None:
            optimized.append(instr)
            if op:
                used_vars.add(arg1)
                used_vars.add(arg2)
            else:
                if not arg1.isdigit():
                    used_vars.add(arg1)
    optimized.reverse()
    return optimized

def print_code(stage, code):
    print(f"\n{stage}:")
    for instr in code:
        print(instr)


def optimize_TAC(tac_code):
    print_code("Original Code", tac_code)
    tac_code = copy_propagation(tac_code)
    print_code("After Copy Propagation", tac_code)

    tac_code = constant_propagation(tac_code)
    print_code("After Constant Propagation", tac_code)

    tac_code = constant_folding(tac_code)
    print_code("After Constant Folding", tac_code)

    tac_code = common_subexpression_elimination(tac_code)
    print_code("After Common Subexpression Elimination", tac_code)

    tac_code = dead_code_elimination(tac_code)
    print_code("After Dead Code Elimination", tac_code)

    print_code("Final Optimized Code", tac_code)


if __name__ == "__main__":
    tac = [
        "t1 = 5",
        "t2 = t1",
        "t3 = t2",
        "t4 = t3 + 10",
        "t5 = t4 + 0",
        "t6 = t4 + 0",
        "t7 = t5 + t6",
        "t8 = t7",
        "a = t8",
        "b = a + 0",
        "c = b + 2",
        "d = c + 3",
        "e = d"
    ]

    optimize_TAC(tac)

