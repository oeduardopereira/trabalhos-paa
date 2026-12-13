from itertools import combinations


def exhaustive_discount(prices, counter=None):
    """
    Maior desconto possível na promoção "compre 3, pague 2", por busca exaustiva.

    prices  : lista de preços inteiros positivos (não é modificada)
    counter : opcional, lista [0]; acumula em counter[0] as comparações de preços
    """

    def explore(remaining, groups, leftovers):
        if groups == 0:
            return 0  # whatever is left is paid in full

        first, others = remaining[0], remaining[1:]
        best = 0

        # Option 1: the first product is left out of every trio
        if leftovers > 0:
            best = explore(others, groups, leftovers - 1)

        # Option 2: the first product forms a trio with each pair (j, k), j < k
        for j, k in combinations(range(len(others)), 2):
            # lowest price in the trio (exactly 2 comparisons)
            lowest = first
            if others[j] < lowest:
                lowest = others[j]
            if others[k] < lowest:
                lowest = others[k]
            if counter is not None:
                counter[0] += 2

            # remove the two partners and solve the remaining subproblem
            new_remaining = others[:j] + others[j + 1:k] + others[k + 1:]
            total = lowest + explore(new_remaining, groups - 1, leftovers)

            if total > best:
                best = total

        return best

    n = len(prices)
    return explore(list(prices), n // 3, n % 3)