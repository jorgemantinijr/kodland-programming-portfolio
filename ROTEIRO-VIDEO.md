# Roteiro rápido — demonstração do Quiz Game

Duração sugerida: 3 a 4 minutos.

## 1. Apresentação do prompt
"Vou demonstrar um Quiz Game, um jogo de perguntas e respostas. Este foi o prompt que eu usaria para pedir uma primeira versão a uma IA: criar um quiz em HTML, CSS e JavaScript, com três perguntas, quatro alternativas, pontuação, resultado final e opção de reiniciar. Também peço código simples e organizado. É um bom prompt porque define a tecnologia, as funcionalidades e o formato esperado."

## 2. Mostrar o jogo funcionando
"Vou começar o jogo e escolher uma alternativa. Quando clico, o navegador dispara um evento de clique. O JavaScript verifica a alternativa escolhida. Se estiver correta, soma pontos; depois atualiza a pontuação e mostra a próxima pergunta."

## 3. Explicar o código
"Estas variáveis guardam o estado do jogo: a pergunta atual e a pontuação. A função showQuestion mostra a pergunta e cria os botões. Cada botão recebe um evento de clique. A função checkAnswer compara a escolha com a resposta correta. A condição if/else decide se os pontos aumentam. Quando não existem mais perguntas, finishGame mostra o resultado."

## 4. Alterar uma regra e testar
"Agora vou mudar a regra: cada resposta correta vale 20 pontos em vez de 10. Antes de executar, espero que três respostas corretas resultem em 60 pontos. Vou salvar e jogar novamente para conferir. O resultado confirma nossa previsão."

## 5. Fechamento
"Esse exemplo mostra como uma ação do jogador gera um evento, o programa altera seu estado e a tela apresenta o resultado. Essa sequência aparece em muitos jogos e aplicações."
