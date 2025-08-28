def validate_name(name):
    try:
        if not isinstance(name, str):
            raise TypeError("O nome deve ser uma string.")
        if not name.strip():
            raise ValueError("O nome não pode ser vazio.")
        if not all(char.isalpha() or char.isspace() for char in name):
            raise ValueError("O nome deve conter apenas letras e espaços.")
        print(f"O nome '{name}' é válido.")
    except TypeError as e:
        print(f"Erro: {e}")
    except ValueError as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    # Exemplo de uso
    input_name = input("Digite um nome: ")
    validate_name(input_name)
    
   #2 

def divide_numbers():
    try:
        num1_str = input("Digite o primeiro número inteiro: ")
        num2_str = input("Digite o segundo número inteiro: ")

        num1 = int(num1_str)
        num2 = int(num2_str)

        result = num1 / num2
        print(f"O resultado da divisão é: {result}")

    except ValueError:
        print("Erro: Um dos valores digitados não é um número inteiro válido.")
    except ZeroDivisionError:
        print("Erro: Não é possível dividir por zero.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

if __name__ == "__main__":
    divide_numbers()
    
    #3
    
    def factorial(n):
    if not isinstance(n, int):
        raise TypeError("O elemento não é um número inteiro.")
    if n < 0:
        raise ValueError("Não é possível calcular o fatorial de um número negativo.")
    if n == 0:
        return 1
    else:
        res = 1
        for i in range(1, n + 1):
            res *= i
        return res

def calculate_factorials_from_list(numbers):
    results = {}
    for item in numbers:
        try:
            fact = factorial(item)
            results[item] = fact
        except TypeError as e:
            results[item] = f"Erro: {e}"
        except ValueError as e:
            results[item] = f"Erro: {e}"
    return results

if __name__ == "__main__":
    # Exemplos de uso
    list1 = [5, 3, 0, 10]
    print(f"Resultados para {list1}: {calculate_factorials_from_list(list1)}")

    list2 = [4, -2, 7]
    print(f"Resultados para {list2}: {calculate_factorials_from_list(list2)}")

    list3 = [6, "abc", 1]
    print(f"Resultados para {list3}: {calculate_factorials_from_list(list3)}")

    list4 = ["xyz", -5]
    print(f"Resultados para {list4}: {calculate_factorials_from_list(list4)}")

#4
import os

def count_words_and_lines(filename):
    if not os.path.exists(filename):
        print(f"Erro: O arquivo '{filename}' não foi encontrado no diretório atual.")
        return

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            line_count = 0
            word_count = 0
            for line in file:
                line_count += 1
                words = line.split()
                word_count += len(words)
        print(f"O arquivo '{filename}' possui:")
        print(f"- {line_count} linhas")
        print(f"- {word_count} palavras")
    except Exception as e:
        print(f"Ocorreu um erro ao ler o arquivo: {e}")

if __name__ == "__main__":
    file_to_check = input("Digite o nome do arquivo de texto: ")
    count_words_and_lines(file_to_check)

#5
import os

def validate_name(name):
    if not isinstance(name, str):
        raise TypeError("O nome deve ser uma string.")
    if not name.strip():
        raise ValueError("O nome não pode ser vazio.")
    if not all(char.isalpha() or char.isspace() for char in name):
        raise ValueError("O nome deve conter apenas letras e espaços.")
    return True

def format_name(name):
    return ' '.join(word.capitalize() for word in name.split())

def save_name_to_file(filename, name):
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(name)
        print(f"Nome formatado salvo com sucesso em \'{filename}\'.")
    except IOError as e:
        print(f"Erro de I/O ao salvar o arquivo: {e}")
    except Exception as e:
        print(f"Ocorreu um erro inesperado ao salvar o arquivo: {e}")

if __name__ == "__main__":
    input_name = input("Digite o nome completo: ")
    output_filename = input("Digite o nome do arquivo para salvar (ex: nome.txt): ")

    try:
        validate_name(input_name)
        formatted_name = format_name(input_name)
        save_name_to_file(output_filename, formatted_name)
    except TypeError as e:
        print(f"Erro de validação: {e}")
    except ValueError as e:
        print(f"Erro de validação: {e}")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

