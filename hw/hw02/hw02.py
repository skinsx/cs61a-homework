from operator import add, mul

def square(x):
    return x * x

def identity(x):
    return x

def triple(x):
    return 3 * x

def increment(x):
    return x + 1


SOURCE_FILE = __file__


def product(n, term):
    """Return the product of the first n terms in a sequence.

    n: a positive integer
    term: a function that takes an index as input and produces a term

    >>> product(3, identity)  # 1 * 2 * 3
    6
    >>> product(5, identity)  # 1 * 2 * 3 * 4 * 5
    120
    >>> product(3, square)    # 1^2 * 2^2 * 3^2
    36
    >>> product(5, square)    # 1^2 * 2^2 * 3^2 * 4^2 * 5^2
    14400
    >>> product(3, increment) # (1+1) * (2+1) * (3+1)
    24
    >>> product(3, triple)    # 1*3 * 2*3 * 3*3
    162
    """
    "*** YOUR CODE HERE ***"
    prd = 1
    for i in range(1, n + 1):
        prd = prd * term(i)
    return prd


def accumulate(fuse, start, n, term):
    """Return the result of fusing together the first n terms in a sequence 
    and start.  The terms to be fused are term(1), term(2), ..., term(n). 
    The function fuse is a two-argument commutative & associative function.

    >>> accumulate(add, 0, 5, identity)  # 0 + 1 + 2 + 3 + 4 + 5
    15
    >>> accumulate(add, 11, 5, identity) # 11 + 1 + 2 + 3 + 4 + 5
    26
    >>> accumulate(add, 11, 0, identity) # 11 (fuse is never used)
    11
    >>> accumulate(add, 11, 3, square)   # 11 + 1^2 + 2^2 + 3^2
    25
    >>> accumulate(mul, 2, 3, square)    # 2 * 1^2 * 2^2 * 3^2
    72
    >>> # 2 + (1^2 + 1) + (2^2 + 1) + (3^2 + 1)
    >>> accumulate(lambda x, y: x + y + 1, 2, 3, square)
    19
    """
    "*** YOUR CODE HERE ***"
    for i in range(1, n + 1):
        start = fuse(start, term(i))
    return start
         


def summation_using_accumulate(n, term):
    """Returns the sum: term(1) + ... + term(n), using accumulate.

    >>> summation_using_accumulate(5, square) # square(1) + square(2) + ... + square(4) + square(5)
    55
    >>> summation_using_accumulate(5, triple) # triple(1) + triple(2) + ... + triple(4) + triple(5)
    45
    >>> # This test checks that the body of the function is just a return statement.
    >>> import inspect, ast
    >>> [type(x).__name__ for x in ast.parse(inspect.getsource(summation_using_accumulate)).body[0].body]
    ['Expr', 'Return']
    """
    return accumulate(add, 0, n, term)


def product_using_accumulate(n, term):
    """Returns the product: term(1) * ... * term(n), using accumulate.

    >>> product_using_accumulate(4, square) # square(1) * square(2) * square(3) * square()
    576
    >>> product_using_accumulate(6, triple) # triple(1) * triple(2) * ... * triple(5) * triple(6)
    524880
    >>> # This test checks that the body of the function is just a return statement.
    >>> import inspect, ast
    >>> [type(x).__name__ for x in ast.parse(inspect.getsource(product_using_accumulate)).body[0].body]
    ['Expr', 'Return']
    """
    return accumulate(mul, 1, n, term)


def make_repeater(f, n):
    """Returns the function that computes the nth application of f.

    >>> add_three = make_repeater(increment, 3)
    >>> add_three(5)
    8
    >>> make_repeater(triple, 5)(1) # 3 * (3 * (3 * (3 * (3 * 1))))
    243
    >>> make_repeater(square, 2)(5) # square(square(5))
    625
    >>> make_repeater(square, 3)(5) # square(square(square(5)))
    390625
    """
    "*** YOUR CODE HERE ***"
    def repeater_f(x):
        for i in range(n):
            x = f(x)
        return x
    return repeater_f

# 考试题目
#
# （5 分）You Again
#
# 实现 again，它接受一个函数 f 作为参数。again 函数返回最小的非负整数 n，
# 使得存在某个非负整数 m 满足 m < n 且 f(n) == f(m)。
# 假设 f 接受非负整数，并且至少有两个不同的非负参数会返回相同的值。
#
# 约束：
# - 第 2、4、5 行必须以 while 或 if 开头。
# - 第 6、7 行必须包含 return 或 =。
#
# 说明：下面 again 函数体中的行号从 n = 1 所在行为第 1 行开始计数。

def parabola(x):
    """抛物线函数（用于测试 again 函数）。"""
    return (x - 3) * (x - 6)


def vee(x):
    """V 形函数（用于测试 again 函数）。"""
    return abs(x - 2)


def again(f):
    """返回最小的非负整数 n，使得存在非负整数 m < n 且 f(n) == f(m)。

    假设 f 接受非负整数，并且至少有两个不同的非负参数会返回相同的值。

    >>> again(parabola)  # 抛物线(4) == 抛物线(5)
    5
    >>> again(vee)  # V 形函数(1) == V 形函数(3)
    3
    """
    n = 1
    while True:  # 第 2 行（必须以 while 或 if 开头）
        m = 0
        while m < n:  # 第 4 行（必须以 while 或 if 开头）
            if f(m) == f(n):  # 第 5 行（必须以 while 或 if 开头）
                return n  # 第 6 行（必须包含 return 或 =）
            m += 1  # 第 7 行（必须包含 return 或 =）
        n = n + 1


# 下一题
#
# 函数 tik 接受一个参数 tok，并返回一个函数 insta。insta 接受一个参数 gram。
# insta 函数在同一行打印 tok 和 gram，两者之间用一个空格分隔，并且没有 return 语句。
# 它的实现已被故意省略。
#
# i.（4.0 分）Python 交互式解释器在求值以下表达式时会显示什么？
#
#     tik(tik(5)(print(6)))(print(7))
#
# 请将答案填写在下方。

def tik(tok):
    """返回一个函数，该函数接受 gram 并在同一行打印 tok 和 gram。

    >>> tik(5)(6)
    5 6
    """
    def insta(gram):
        ...  # 此函数的实现已被故意省略。
    return insta


# 答案：
# 6
# 5 None
# 7
# None None

