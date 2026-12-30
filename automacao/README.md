# Automação Bloquinhos Verdes — Mikael Kenedy Mota

GitHub `mikazera` · Kaggle `mikaelkenedymota` · criado em 30/12/2026, show-first, nada publicado sem OK do Mikael.

## A verdade sobre os "mais de 330 GB" (sem enrolação)

- **330 GB NÃO é armazenamento.** É a **memória RAM da máquina virtual TPU** do Kaggle: 96 núcleos, 330 GB de RAM da VM, sessão de até 9h, **quota de 20h por semana**.
- **CPU grátis:** 4 núcleos, ~30 GB de RAM, sessão de até 12h. Medido na conta em 30/12/2026: 4 núcleos, 33,66 GB de RAM total.
- **GPU grátis:** P100 ou T4 x2, ~29 GB de RAM, **quota de 30h por semana** (conta nova pode esperar liberação do acelerador — aconteceu aqui: "Account too new to use accelerators").
- **Armazenamento salvo de verdade:** **20 GB** em `/kaggle/working` por notebook, mais os limites de datasets/modelos privados da conta (tela de Settings mostrou 0/214,75 GB). Não é disco infinito nem servidor permanente.
- **Google pessoal continua cheio:** 15,007 GiB de 15 GiB em 30/12/2026, Gmail para em 08/01/2027 se nada liberar. Kaggle não substitui o Google Fotos: são coisas diferentes. Regra mantida: download primeiro, cópia verificada, só então liberar espaço, com OK no escopo exato.

Ou seja: o Kaggle dá **computador forte grátis por horas** (núcleos + RAM + GPU/TPU) para estudar, rodar modelo aberto, transcrever com Whisper e analisar dados grandes. Ele não dá 330 GB de HD. Usar dentro dos termos: uso pessoal/estudo/prova; serviço para cliente roda fora da quota; nada de vender computação, spam ou servidor permanente.

## A verdade sobre os bloquinhos verdes

- O gráfico de contribuições do GitHub pinta **o dia em que o commit real foi feito e enviado (push)**, com o e-mail ligado à conta `mikazera`.
- **Sem backdating** (não voltar a data do commit para fingir dia passado), sem commit vazio fingido, sem bot: isso quebra a regra do GitHub e não traz cliente nem Pix.
- O jeito certo e bem preenchível: **todo dia de trabalho real, 1 registro honesto + 1 commit + push naquele dia.** Em semanas, o gráfico fica verde de verdade — e cada bloquinho tem prova do que foi feito.
- Commit só local (sem push) **não aparece** no perfil. Publicar depende do OK do Mikael no conteúdo exato.

## O que tem aqui

| Arquivo | O que faz |
|---|---|
| `diagnostico_kaggle.py` | Mede a máquina atual (local ou Kaggle): núcleos, RAM, disco, GPU/TPU detectadas. `--json` ou `--salvar registros/diagnostico.md` |
| `registro_diario.py` | Cria/atualiza `registros/AAAA-MM-DD.md` com o trabalho real do dia e métrica honesta (incluindo zero) |
| `fila_projetos_2027.py` | Fila bolso/Pix 2027 em `fila_2027.json`: `listar`, `proximo`, `concluir`, `adicionar` |
| `test_automacao.py` | Testes: `python3 -m unittest test_automacao -v` |
| `registros/` | Registros diários e diagnósticos salvos |

## Rotina diária (5 minutos, trabalho de verdade)

```bash
cd automacao-bloquinhos-verdes
python3 diagnostico_kaggle.py --salvar registros/diagnostico.md   # quando rodar no Kaggle
python3 registro_diario.py --nota "o que fiz hoje" --projeto "nome" --metrica "abordagens=0 pix=0"
python3 fila_projetos_2027.py proximo
python3 -m unittest test_automacao -v
# só com OK do Mikael, no dia:
git add . && git commit -m "progresso real do dia" && git push
```

## Regras salvas

1. Mikael comanda e dá prioridade; Samuel executa, verifica, corrige e responde.
2. Show-first: mostrar tela/conteúdo, publicar/abordar só com OK no texto, prospecto e preço exatos.
3. Tudo grátis, sem cartão, sem assinatura, sem compra sem aprovação no valor exato.
4. Segredo (senha/token/chave) só no cofre seguro — nunca no chat, no código ou no commit.
5. Número real sempre, incluindo zero: hoje abordagens 0, clientes 0, Pix R$ 0.
6. PT-BR, modo noturno, Brave primeiro, tela mostrada com ponteiro.
7. Parada é parada: monitoramento da loja, Angela e checagem do Instagram seguem desligados desde 29/12/2026 até ordem explícita.
