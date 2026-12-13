from itertools import combinations


def exhaustive_discount(prices, counter=None):
    """
    Maior desconto possível na promoção "compre 3, pague 2", por busca exaustiva.

    prices  : lista de preços inteiros positivos (não é modificada)
    counter : opcional, lista [0]; acumula em counter[0] as comparações de preços
    """

    def explore(remaining, groups, leftovers):
        # remaining: preços ainda não decididos
        # groups:    quantos trios ainda precisam ser formados
        # leftovers:    quantos produtos ainda podem ser pagos integralmente
        if groups == 0:
            return 0     # o que restou é pago integralmente

        first, others = remaining[0], remaining[1:]
        best = 0

        # Opção 1: o primeiro produto fica fora de qualquer trio
        if leftovers > 0:
            best = explore(others, groups, leftovers - 1)

        # Opção 2: o primeiro produto forma um trio com cada par (j, k), j < k
        for j, k in combinations(range(len(others)), 2):
            # menor preço do trio (exatamente 2 comparações)
            lowest = first
            if others[j] < lowest:
                lowest = others[j]
            if others[k] < lowest:
                lowest = others[k]
            if counter is not None:
                counter[0] += 2

            # remove os dois parceiros e resolve o subproblema restante
            new_remaining = others[:j] + others[j + 1:k] + others[k + 1:]
            total = lowest + explore(new_remaining, groups - 1, leftovers)

            if total > best:
                best = total

        return best

    n = len(prices)
    return explore(list(prices), n // 3, n % 3)