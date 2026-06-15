# Atividade Prática — Hash no Mundo Real (AED2)

---

Nesta atividade o foco é entender como a hash entra como uma ferramenta de **segurança, identidade e integridade de dados**.

O código foi feito em Python e está dividido exatamente nas 3 partes pedidas na atividade.

---

## 🧱 Como o Código Funciona

### Parte 1 — Sistema de Senhas (Segurança)
* **Como o cadastro funciona:** O sistema nunca guarda a senha real do utilizador em texto limpo. Ele gera um `salt` (16 bytes totalmente aleatórios) e passa tudo pela receita do **PBKDF2 com SHA-256 rodando 100.000 vezes**. O que vai para o banco é só o utilizador, o salt e o hash final.
* **Como o login funciona:** Como o hash é de via única (não dá para "descriptografar"), quando o utilizador tenta logar, o sistema pega a senha que ele digitou, junta com o `salt` que já estava guardado e calcula o hash de novo. Se os dois hashes baterem, o login é liberado.
* **Para que serve o Salt?** Se dois utilizadores criarem a mesma senha (ex: "123456"), os hashes deles no banco ficam totalmente diferentes por causa do salt aleatório, protegendo contra hackers.

### Parte 2 — Git Simplificado (Identidade de Conteúdo)
* Aqui o hash funciona como o "CPF" de um arquivo. Usamos o algoritmo **SHA-1** (o padrão do Git).
* **Efeito Avalanche:** O teste no código passa dois arquivos quase idênticos, mudando apenas um ponto de exclamação no final (`"versao 1 do arquivo"` vs `"versao 1 do arquivo!"`). O hash muda da água para o vinho. É assim que o Git sabe instantaneamente se mudasse uma única linha de código no teu projeto.

### Parte 3 — Blockchain (Integridade em Cadeia)
A Blockchain junta a ideia de identidade de conteúdo (do Git) com segurança, criando uma corrente imutável onde o passado não pode ser alterado.
* **Classe `Bloco`:** É a página do livro. Guarda o índice, os dados da transação e a assinatura do bloco anterior (`hash_anterior`).
* **Classe `Blockchain`:** É o livro inteiro. Começa com o **Bloco Gênese** (bloco zero). Cada bloco novo que entra pega automaticamente o hash do último bloco que estava na corrente.
* **Teste de Fraude:** No código de teste, simulamos um ataque hacker alterando os dados do Bloco 1. O método `verificar_integridade` detecta a fraude na hora, porque a alteração quebra o hash do Bloco 1 e desalinha o Bloco 2 que vinha logo a seguir.

---