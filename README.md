# 🧮 Laboratório: Construindo uma Calculadora em Python

## 🎯 Objetivo

Desenvolver uma calculadora simples em Python, utilizando os conceitos de programação estudados durante o bootcamp:

- Entrada de dados com `input()`;
- Exibição de informações com `print()`;
- Conversão de tipos com `int()` e `float()`;
- Estruturas condicionais: `if`, `elif` e `else`;
- Estruturas de repetição.

O programa deverá realizar operações matemáticas e permitir que a pessoa usuária execute vários cálculos sem precisar reiniciar a aplicação.

A implementação será realizada no arquivo `main.py` e deverá atender aos testes automatizados disponíveis em `test.py`.

---

## 1. Criando sua cópia do projeto

Antes de começar a desenvolver, você precisará criar uma cópia do repositório na sua própria conta do GitHub.

### 1.1. Faça um Fork do repositório

1. Acesse o repositório disponibilizado pela pessoa instrutora.
2. Clique no botão **Fork**, localizado no canto superior direito.
3. Clique em **Create fork** para criar sua própria cópia.

Pronto! Agora você terá uma cópia do projeto na sua conta do GitHub.

### 1.2. Clone seu repositório

Acesse o repositório que acabou de criar na sua conta do GitHub.

1. Clique no botão **Code**.
2. Copie a URL HTTPS.
3. Abra o terminal na sua área de trabalho e execute:

```bash
git clone URL_DO_SEU_REPOSITORIO
```

Substitua `URL_DO_SEU_REPOSITORIO` pelo endereço HTTPS copiado do GitHub.

### 1.3. Acesse a pasta do projeto

Entre na pasta criada pelo Git:

```bash
cd NOME_DO_REPOSITORIO
```

Para abrir o projeto no VS Code, execute:

```bash
code .
```

Você também pode abrir a pasta diretamente pelo VS Code.

### 1.4. Conheça os arquivos do projeto

A estrutura inicial deverá ser semelhante a esta:

```text
calculadora/
├── main.py
├── README.md
└── test.py
```

- **main.py:** arquivo onde você deverá desenvolver sua calculadora.
- **test.py:** arquivo que contém os testes automatizados para verificar sua solução.
- **README.md:** documentação com as orientações do laboratório.

**Importante:** não altere o arquivo `test.py`. Os testes já estão preparados para verificar os requisitos da atividade.

---

## 2. Requisitos do programa

O programa deverá ser desenvolvido no arquivo `main.py` e seguir o fluxo abaixo:

1. Mostrar o título `=== CALCULADORA ===`.
2. Apresentar um menu com quatro opções:

   - `1 - Adição`
   - `2 - Subtração`
   - `3 - Multiplicação`
   - `4 - Divisão`

3. Perguntar qual operação será realizada.
4. Solicitar dois números, que podem ser inteiros ou decimais.
5. Executar a operação escolhida.
6. Mostrar o resultado no formato `Resultado: valor`.
7. Perguntar se a pessoa usuária deseja realizar outra operação, utilizando `(s/n)`.
8. Repetir o processo enquanto a resposta for `s`.
9. Quando a pessoa usuária decidir encerrar, mostrar `Calculadora encerrada.`.

### Exemplo de execução

Confira o exemplo de funcionamento da calculadora:

[Assistir à demonstração da calculadora](https://drive.google.com/file/d/1sLQjz69RWMogIbpvsL5yIpBaUpxaG4ES/view?usp=sharing)

---

## 3. Regras de cada operação

A calculadora deverá respeitar as seguintes regras:

| Opção | Operação | Comportamento esperado |
|---|---|---|
| 1 | Adição | Somar os dois números. |
| 2 | Subtração | Subtrair o segundo número do primeiro. |
| 3 | Multiplicação | Multiplicar os dois números. |
| 4 | Divisão | Dividir o primeiro número pelo segundo. |

### Regras adicionais

**Divisão por zero**

Se o segundo número for `0`, a calculadora não deverá realizar a divisão. Nesse caso, deverá mostrar:

```text
Não é possível dividir por zero.
```

**Operação inválida**

Se a pessoa usuária escolher uma opção diferente de `1`, `2`, `3` ou `4`, o programa deverá mostrar:

```text
Operação inválida.
```

---

## 4. Analise o fluxograma

Antes de começar a implementar sua solução, observe o fluxograma disponibilizado.

Ele representa a sequência de decisões e ações que a calculadora deverá executar.

[📊 Abrir fluxograma da calculadora](https://viewer.diagrams.net/?tags=%7B%7D&lightbox=1&highlight=0000ff&edit=_blank&layers=1&nav=1&title=calculadora.drawio&dark=auto#R%3Cmxfile%3E%3Cdiagram%20name%3D%22P%C3%A1gina-1%22%20id%3D%226hF631zXS3W0ISeplb1g%22%3E7V1bc5s8Gv41nrQX8Qhxsi%2FjpOmm28M3m5nd7t7JRrFpMfIHOKdfvxJIGLDAgIXBaTLTGsRJ6D3oeQ96GenX6%2BfPAdqsvhEHeyMInOeRfjOCcGpbNv1hLS9Ji65pZtKyDFwnadN2DffuK%2BaNgLduXQeHuRMjQrzI3eQbF8T38SLKtaEgIE%2F50x6Il3%2FqBi3xXsP9Ann7rf9xnWiVtE6gvWv%2FB3aXK%2FFkzZomR9ZInMzfJFwhhzxlmvRPI%2F06ICRKttbP19hjoyfGJbnutuRo2rEA%2B1GdC0jw%2BL9f%2F%2Fa%2B3Px2r6w1%2BvxlBn5cGsldsLM3Crvb8qYwehGDwk6%2F57skiFZkSXzkfdq1zgKy9R3Mngzo3u6cr4RsaKNGG3%2FhKHrhBEfbiNCmVbT2%2BFHsC2bQdLrLKY%2BCJY4qXkdPzntE3pZ3NR1oyqKYrHEUvNATAuyhyH3MvzPirLJMz0sv%2FYu4dDQg4Hx9Sak8nhqaZluGDcyJPeEP5lyuGSB%2Fy5BsgwXmd9nRiG5kurVriinXgIpWAyrGPTk8hOdAbVM1tXN0aUoEvY7kPK3cCN9vUEyCJ6oz8%2BMQRgH5nSoamA5F5hUXgYtY9%2BPWwB1d66Mr7TFWuyNoefTJs3numdbfW6ZiZgvikWCkX9GDHlNYlw4Kfn8IlvMP9EL6ykD8fEx%2B2RFomsmOBifi6Me4V%2BKudGuZ3N2PXH%2BLAtEJOoZzcZDxJutzFLjzrct7T4nCt%2Bhbu%2F6SblyEF%2Fx9cRDh58wg7hN1ldW6gMvb005Fa5Y1hpxDhNhCUx9rMCeqEICO%2BGGiUCjN8xFKe1BCacMcPEBzMX5gnxhVVCyM%2FFc0pxKXGy1Ehcqn2wt6P0zlbMZ42KVA4oofWLuOkxAGh%2B4r7wkjzYZNC%2FGLm7OReUNbHqgwiaG3%2BP51Ir43GdkdQR3Ef7Fo6re3bPujuJ73WNujx3emMyb6j9qiJiWVkCkwtqCQs%2FozaIHe5OEhxJ1MjZr9Z4qhZg1LDvUj5VDQ8RwEEYDr6zqCeH%2F3TZUM6pOJmZvXLmFtkexeCM060ChYkfV8S%2FsyOwSSVmiD7%2FyQGob1YVMVXgo3yO8BMmXgWi0MlbYl%2FU2hVfxKU0aD5RZ5HFPFUIoy9W07QGW2BlS62RWgsutwUcwcdJOehTwPe2QZoDWTbRy4tBtMIeSP%2FbU70JzxHtxnnGrneozorjfsgbTRJ0yR42Dt%2BoxsFlqz5%2FnzcMPp2gV78qaUS2sz58U18hZbDzkkiNG7v8BBgBw0vmjErS2YcSLhRcFkghFNI6%2F%2BzKIFrowLhf9KCaCQT2qdAwo6Dj%2FZ9WNT7P6X3y7euXnO7b1k9zLiwhv30Il6d4thgxx1rWmBugkc6sy%2Fok0V0lwgs7NAkZNBoUgxdG91CgBsd439Lf1x8KgTjw4wODwBsHoGoIzFgIXN%2Fp%2BZOJSqefZw3sWgqPsd91Habar7o0uO0uO%2B44eocg4qnQDnaPF7GYvGZWYsogD5oWCRWWx0HAHjshslI0VZEFzSf%2FdkncNu%2BZkvbY7H5Q8dKiiGajunz3bfR6tytHQ%2BWt%2B2LODlUSP2fcAqB8zgA3bjPrpOS%2B4qUWSHTirerI3VJbBlFulO4bhodGUMMQF3JxUeuOOm3MmbmHIDvMBzzG3jPuMk2Vn1Sicl0RKHAYFtuE28FYFLlBlORsFwgkYeWtuTrgwn2CTWfAhEp0H1MwDRUHlU%2Bjg3CjdmWrtiBSHPwRXbV0wEGKaVk6v67tgXKfm7c87qKo3bc5JLfVjGrW0cKZeCkOcglz2ESDRd01qKZPdCKCPyqUMkV4ODRgWPuBwquUs3Qk6M62SBEK11DMSQwCerCJ8KnkkNal0hcagyywueUZoXHFaelwDI7fGT3AE8SD3dF37SdDE7DxAxGSpDQH1JoogBjbIRoF1AqDQG1EaCDdCACdQDK%2BtIgTXkeT%2BDFNhegJVVP%2F%2FrBFCqViLu6aDUULJLWsGrspyTQ6gLnhZ1GXpnqEtlGi88owRCOKxE3kl%2BnU8L1PWeyVutycEYaPpw3VSGykTevgTxpKCrX2%2BWfSzoek%2F4rQe6RMJv%2FbSqE2CwAWT8Ds%2BdJcNXxaTPQ8BKPy2wssyugJWlNOzQUyJlG71sDSvsMIFHKmrrjMIOfbmz4FQshG%2B%2BPKNDoPX1y3dN%2F%2FXTW%2F%2F859%2Bvn7%2BiJb292hVTAxVM%2BYv3tmRK2h3YwG1VSchzEMw%2BEJRdEMlBAahai13eAVRzAGWcFkBN7K4AlF6rVMf5ZOaR0fB8ptroGo5mV418o8N6g6KE%2BHE6%2F9UaB2UCVeLxpZoPu%2BwiQJLlCQt3zYSqhSTZEkHS9%2FIS8%2BbttDMPr64S7%2Bg9R%2FOaruhq5RnuNZqn1wrvnKfa288q72PehULpgYPK4uRawcxrBQ2Iq9TzmdKiSj3V0NqpBQp2M4qBZahq04Paod56zzqplnqfKsPUVJJSHkfq26KVvzjY0zu9qu5aa0mOL5HF1uENHVACf9scg23oZNWzUQZrvYCwwki463V2Ocu41QxRaz3LuDBDpEBSvQdbZRqYeI%2BTq5UrViST7vrEx0nLrcvG4WSr%2B3VYMJlNUKBYx6v7xdB3rpaSNa%2FvmunP0EzCYE1rhhZzlqqy5o5TTLCBYhqEoZoeq2%2BoKtdDqbEhCGRDcwwyfwVyldR0Pazf9GK5vK71GzyNftutUn9XcW9PxUnN8wMqbq9OjzoVp3IxsdHXYphK7HUasGVrBRJ1rYxOVCY5rgCx51%2FrQWbrKZ1hahcg62xf2gWae7bdtMi8yoLvSqu8CTfMwFxG8hdvEkwv1TtUsaGXzAk8TaBcLdlgDMzp7i9P6AmHZqUQq9HldCPpn1LFJoh85nGJu7Q2GYmpHlJQh%2BJyJHFIndCOonxYvqQEGFcu%2F0ruECXngZzWqSqucysBZMfW16nhPyqGHdW4j%2BSSplDDWENxSisHLIaZByynLv1ovY36R3elJQc7MdJ4U1pssAxyXPzY1ycsqPiYwAnPdVC2vOxJSsnCQmI9nV66QhlNQEY%2Ffpp0p8uVKmYvkMOcjO18jR6DO2akOEF%2BgzyrGEVOUffdH%2FkUAhTOIVpPc0hVjNo%2B7BhUF6M%2BFvkehwZaOjQqQPwA4EAdg6O36miVQ9duvq%2F0UbQGAzvKxMnawUIMM7trmGyDMdwNeo1awzvULgPgyoHAoXLzDg7xLxRTGXnua1zntPby9EG8AdlGQZmFRI0Z8IHORbf%2BxwM%2BZ8mrKDB8pN%2FH2issqhfct6YK722lzL8VIctVF6U284aEUfyRhDIuzhB0uUVBbFr7kk%2BUSOzq4v2k9x9KxKXdF006LahL%2BTyFbcLonxpjkZskvmKiogyqnPdbFpSoXLL0ptexnyp3UL4Ki7NK%2B1VY73UnDldLnRYssb7WYslZAL4BiW0DzeE%2B5XsVxQYFUisJeQ6i2Mc35HRjmpfCnsp6VQpOnysih5jU0mC1xoFiXuztJAHdUclCyvYfl6uzkLKYjKVkHaVcK%2BgK1Xtf7truU0ma%2BlcNszImCzXIPqFeoF6Vv7UYCYKaboyn%2Bw9QHxiqpPSZB4YO%2B4f2F6X19UFC3vJ9FylKFRO1uMN45yb5tKcjPgBDj7D%2FXxOlWIg9l1iePX4BRuaomRRUY%2BGLHRB0ZqvCaS0e3%2BOyIpMywPRMuXuzGj945GmxQkE05qwWkTJWl4DPZKAZIpLyHztwmfhqGA9qk82zlJfuvt9d3%2F3I0C25o%2BLAYpFu0Cr417oiW83KAIMl27SEbLcM656WZmaBZm0yWuluQNiL7KYfNqbfiMPMjk%2F%2FBw%3D%3D%3C%2Fdiagram%3E#%7B%22pageId%22%3A%226hF631zXS3W0ISeplb1g%22%7D)

Durante a análise, procure identificar:

- Em quais momentos o programa precisa tomar decisões?
- Em qual momento a estrutura de repetição deve ser utilizada?
- O que acontece quando a pessoa escolhe uma operação inválida?
- Como o programa deve tratar uma divisão por zero?

---

## 5. Testando sua solução

Depois de implementar a calculadora, você deverá executar os testes automatizados para verificar se o programa atende aos requisitos.

### 5.1. Execute os testes

Abra o terminal do VS Code, dentro da pasta do projeto, e execute:

```powershell
python -m pytest test.py -v
```

### 5.2. Entenda os resultados

Os testes simulam diferentes entradas para verificar os seguintes cenários:

1. O menu deve exibir o título e as quatro opções corretamente.
2. A adição deve calcular corretamente dois números.
3. A subtração deve respeitar a ordem dos números.
4. A multiplicação deve aceitar números decimais.
5. A divisão deve calcular corretamente dois números.
6. Uma divisão por zero deve apresentar a mensagem `Não é possível dividir por zero.` e não realizar o cálculo.
7. Uma opção diferente das quatro disponíveis deve apresentar a mensagem `Operação inválida.`.

A verificação do título do menu não diferencia letras maiúsculas e minúsculas. Por exemplo, `CALCULADORA` e `calculadora` são aceitos como o mesmo texto.

**Como interpretar o resultado:**

- `PASSED`: o teste foi aprovado.
- `FAILED`: o teste não foi aprovado. Será necessário analisar a mensagem apresentada pelo pytest e corrigir o código.

O objetivo é conseguir executar todos os testes com sucesso.

---

## 6. Entrega do projeto no GitHub

Depois de concluir o desafio e verificar que todos os testes foram aprovados, você deverá enviar suas alterações para o repositório criado na sua conta do GitHub.

### 6.1. Adicione suas alterações

No terminal do VS Code, dentro da pasta do projeto, execute:

```bash
git add .
```

### 6.2. Registre suas alterações

Crie um commit para registrar o que foi desenvolvido:

```bash
git commit -m "Implementa solução da Calculadora"
```

### 6.3. Envie suas alterações para o GitHub

Execute:

```bash
git push
```

Aguarde a conclusão do envio.

### 6.4. Verifique seu repositório

Acesse seu repositório no GitHub e confirme se as alterações realizadas no arquivo `main.py` foram enviadas corretamente.

---

## 7. Entrega da atividade

Depois de enviar seu projeto para o GitHub:

1. Acesse seu repositório no GitHub.
2. Copie o endereço (URL) do seu repositório.
3. Acesse a atividade no Canvas:

[**23.2 - TIFC-FM-TUC-AS2 | Avaliação do Laboratório: Construa uma Calculadora Simples (40 min)**](https://generation.instructure.com/courses/5057/modules/items/3407321)

4. Localize o campo indicado para entrega.
5. Cole o link do seu repositório e finalize o envio conforme as orientações da atividade.

**Importante:** certifique-se de que seu repositório esteja público para que a pessoa instrutora consiga acessar e avaliar sua solução.

---

## ✅ Checklist antes de finalizar

- [ ] Desenvolvi a calculadora no arquivo `main.py`.
- [ ] Implementei as quatro operações matemáticas.
- [ ] Utilizei `input()`, `print()` e conversão de tipos.
- [ ] Utilizei estruturas condicionais.
- [ ] Utilizei uma estrutura de repetição.
- [ ] Tratei a divisão por zero.
- [ ] Tratei operações inválidas.
- [ ] Executei os testes automatizados.
- [ ] Todos os testes foram aprovados (`PASSED`).
- [ ] Executei `git add .`.
- [ ] Executei `git commit`.
- [ ] Executei `git push`.
- [ ] Conferi se o repositório está público.
- [ ] Enviei o link do repositório no Canvas.

**Bom desenvolvimento! 🚀**
