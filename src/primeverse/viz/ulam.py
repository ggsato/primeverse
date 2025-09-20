def ulam_spiral(n:int=10000):
    """
    Return a simple Plotly Figure drawing an Ulam spiral of integers up to n.
    Requires plotly. Points that are prime are highlighted.
    """
    import math
    import plotly.graph_objects as go
    from ..primes import is_prime

    # generate coordinates in spiral order
    x, y = 0, 0
    dx, dy = 1, 0
    step = 1
    coords = [(0,0)]
    num = 1
    while num < n:
        for _ in range(2):
            for _ in range(step):
                if num >= n:
                    break
                x, y = x + dx, y + dy
                coords.append((x, y))
                num += 1
            dx, dy = -dy, dx  # rotate 90°
        step += 1

    xs, ys, ps = [], [], []
    for k, (cx, cy) in enumerate(coords, start=1):
        if is_prime(k):
            xs.append(cx)
            ys.append(cy)
            ps.append(k)

    fig = go.Figure(go.Scattergl(x=xs, y=ys, mode="markers", marker=dict(size=3)))
    fig.update_layout(title=f"Ulam spiral primes ≤ {n}", xaxis=dict(visible=False), yaxis=dict(visible=False))
    return fig
