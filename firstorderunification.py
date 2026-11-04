def occurs(var, expr, subs):
    expr = substitute(expr, subs)

    if var == expr:
        return True

    if isinstance(expr, tuple):
        return any(occurs(var, arg, subs) for arg in expr[1:])

    return False


def substitute(expr, subs):
    if isinstance(expr, str) and expr in subs:
        return substitute(subs[expr], subs)

    if isinstance(expr, tuple):
        return (expr[0],) + tuple(substitute(arg, subs) for arg in expr[1:])

    return expr


def unify_var(var, expr, subs):
    if var in subs:
        return unify(subs[var], expr, subs)

    if isinstance(expr, str) and expr in subs:
        return unify(var, subs[expr], subs)

    if occurs(var, expr, subs):
        return None

    subs[var] = expr
    return subs


def unify(e1, e2, subs=None):
    if subs is None:
        subs = {}

    e1 = substitute(e1, subs)
    e2 = substitute(e2, subs)

    if e1 == e2:
        return subs

    if isinstance(e1, str) and e1.islower():
        return unify_var(e1, e2, subs)

    if isinstance(e2, str) and e2.islower():
        return unify_var(e2, e1, subs)

    if isinstance(e1, tuple) and isinstance(e2, tuple):
        if e1[0] != e2[0] or len(e1) != len(e2):
            return None

        for a, b in zip(e1[1:], e2[1:]):
            subs = unify(a, b, subs)

            if subs is None:
                return None

        return subs

    return None


# Example
E1 = ("Knows", "x", "John")
E2 = ("Knows", "Mary", "y")

print("E1: ",end="")
print(E1)
print("E2: ",end="")
print(E2)
result = unify(E1, E2)

if result is not None:
    print("Unification successful!")
    print("MGU:", result)
    print()
else:
    print("Unification failed!\n")

E1 = ("Knows", "x", "x")
E2 = ("Knows", "Mary", "John")

print("E1: ",end="")
print(E1)
print("E2: ",end="")
print(E2)
result = unify(E1, E2)

if result is not None:
    print("Unification successful!")
    print("MGU:", result)
    print()
else:
    print("Unification failed!\n")