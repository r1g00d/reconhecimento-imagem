# Documentação dos Erros no Código debug.py

Este documento identifica e explica os erros encontrados no código `debug.py`, que implementa um sistema simples de cálculo de total de compras com imposto e desconto.

## Erros Identificados

1. **Erro de Sintaxe na Linha 6**:  
   `item1 = float(input(Preço do item 1? ))`  
   - **Descrição**: Falta as aspas duplas ao redor da string "Preço do item 1? ". Isso causa um `SyntaxError` porque o interpretador não reconhece "Preço" como uma string válida.  
   - **Correção**: Adicionar aspas: `item1 = float(input("Preço do item 1? "))`

2. **Erro de Tipo na Linha 18-19**:  
   `desconto_cupom = (input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))`  
   `desconto = subtotal * (desconto_cupom / 100)`  
   - **Descrição**: `input()` retorna uma string, mas `desconto_cupom` é usado em operações matemáticas. Isso causa `TypeError` ao tentar dividir uma string por 100.  
   - **Correção**: Converter para `float`: `desconto_cupom = float(input(...))`

3. **Erro de Formatação de String na Linha 30**:  
   `print(" Item 2:        R$ {total_item2:.2f}")`  
   - **Descrição**: A string não é um f-string (não começa com `f`), então `{total_item2:.2f}` é tratado como texto literal, não formatado. A saída será " Item 2:        R$ {total_item2:.2f}" em vez de formatar o valor.  
   - **Correção**: Adicionar `f` no início: `print(f" Item 2:        R$ {total_item2:.2f}")`

4. **Erro de Indentação na Linha 36**:  
   `if desconto_cupom > 0:`  
   `print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")`  
   - **Descrição**: O `print` após o `if` não está indentado, causando `IndentationError`. Em Python, blocos de código devem ser indentados.  
   - **Correção**: Indentar o `print`:  
     ```python
     if desconto_cupom > 0:
         print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
     ```

5. **Erro de Tipo na Linha 35**:  
   `if desconto_cupom > 0:`  
   - **Descrição**: Mesmo após corrigir o tipo de `desconto_cupom` para `float`, a comparação com 0 funciona, mas originalmente era string.  
   - **Nota**: Já coberto pelo erro 2, mas reforçado aqui.

6. **Erro de Formatação na Linha 36**:  
   `print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")`  
   - **Descrição**: Mesmo após converter `desconto_cupom` para `float`, o formato `.0f` funciona, mas originalmente causaria erro.  
   - **Nota**: Já coberto pelo erro 2.

## Código Corrigido

Após as correções, o código fica funcional. Aqui está o código corrigido para referência:

```python
# ENTRADA DE DADOS
cliente = input("Qual é seu nome? ")

qtd1 = int(input("Quantidade do item 1: "))
item1 = float(input("Preço do item 1? "))

qtd2 = int(input("Quantidade do item 2: "))
item2 = float(input("Preço do item 2? "))

qtd3 = int(input("Quantidade do item 3: "))
item3 = float(input("Preço do item 3? "))

# CÁLCULOS DOS ITENS
total_item1 = qtd1 * item1
total_item2 = qtd2 * item2
total_item3 = qtd3 * item3

subtotal = total_item1 + total_item2 + total_item3
imposto = subtotal * 0.10

# DESCONTO
desconto_cupom = float(input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
desconto = subtotal * (desconto_cupom / 100)

# TOTAL FINAL
total = subtotal + imposto - desconto

# EXIBIÇÃO
linha = "=" * 31
separador = "-" * 31

print(linha)
print(f" Cliente: {cliente}")
print(linha)
print(f" Item 1:        R$ {total_item1:.2f}")
print(f" Item 2:        R$ {total_item2:.2f}")
print(f" Item 3:        R$ {total_item3:.2f}")
print(separador)
print(f" Subtotal:      R$ {subtotal:.2f}")
print(f" Imposto (10%): R$ {imposto:.2f}")

if desconto_cupom > 0:
    print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")

print(linha)
print(f" TOTAL:         R$ {round(total, 2):.2f}")
print(linha)
```

## Notas Adicionais
- O código original tinha múltiplos erros que impediriam a execução. Após as correções, ele roda corretamente.
- Recomenda-se adicionar tratamento de erros (ex.: try-except para entradas inválidas) para tornar o código mais robusto.
- O cálculo do desconto só é exibido se `desconto_cupom > 0`, o que é uma lógica correta.