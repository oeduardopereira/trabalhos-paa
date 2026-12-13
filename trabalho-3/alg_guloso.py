def guloso(precos):
    precos = sorted(precos, reverse=True)
    desconto = 0

    for i in range(2, len(precos), 3):
        desconto += precos[i]        
        print(f"Desconto atual = {desconto}")

    return desconto

def main():

    precos = [100, 90, 40, 70, 80, 50, 60]
    
    print(f"==> {guloso(precos)}")

if __name__ == "__main__":
    main()