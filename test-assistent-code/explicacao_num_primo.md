# Explicação do Código: Verificador de Números Primos

Este documento explica linha por linha o código Python em `num_primos.py`, que verifica se um número é primo.

## Código Completo

```python
def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

if __name__ == "__main__":
    num = int(input("Digite um número: "))
    if is_prime(num):
        print(f"{num} é primo.")
    else:
        print(f"{num} não é primo.")
```

## Explicação Linha por Linha

1. **`def is_prime(n):`**  
   Define uma função chamada `is_prime` que recebe um parâmetro `n` (o número a ser verificado). A função retorna `True` se `n` for primo e `False` caso contrário.

2. **`if n <= 1:`**  
   Verifica se `n` é menor ou igual a 1. Números menores ou iguais a 1 não são primos.

3. **`return False`**  
   Se a condição acima for verdadeira, retorna `False` imediatamente.

4. **`if n == 2:`**  
   Verifica se `n` é igual a 2. O número 2 é o único número primo par.

5. **`return True`**  
   Se `n` for 2, retorna `True`.

6. **`if n % 2 == 0:`**  
   Verifica se `n` é divisível por 2 (ou seja, se é par). Números pares maiores que 2 não são primos.

7. **`return False`**  
   Se for par, retorna `False`.

8. **`for i in range(3, int(n**0.5) + 1, 2):`**  
   Inicia um loop que itera sobre números ímpares de 3 até a raiz quadrada de `n` (arredondada para baixo). O passo de 2 garante que apenas ímpares sejam verificados, otimizando o processo.

9. **`if n % i == 0:`**  
   Dentro do loop, verifica se `n` é divisível por `i`.

10. **`return False`**  
    Se for divisível, retorna `False` (não é primo).

11. **`return True`**  
    Se o loop terminar sem encontrar divisores, retorna `True` (é primo).

12. **`if __name__ == "__main__":`**  
    Verifica se o script está sendo executado diretamente (não importado como módulo). Permite que o código seja testado quando o arquivo é rodado.

13. **`num = int(input("Digite um número: "))`**  
    Solicita ao usuário que digite um número e converte a entrada para inteiro.

14. **`if is_prime(num):`**  
    Chama a função `is_prime` com o número fornecido.

15. **`print(f"{num} é primo.")`**  
    Se for primo, imprime que o número é primo.

16. **`else:`**  
    Caso contrário.

17. **`print(f"{num} não é primo.")`**  
    Imprime que o número não é primo.

## Notas
- A função usa o algoritmo de divisão de tentativa otimizado, verificando apenas até a raiz quadrada de `n` e pulando números pares.
- Para números grandes, este método é eficiente, mas para aplicações críticas, algoritmos mais avançados como o Crivo de Eratóstenes podem ser considerados.