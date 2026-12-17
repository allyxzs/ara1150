# ARA 1150 · Companheiro de Idosos

[English](README.md) · **Português** · [Español](README.es.md)

![Demonstração do ARA 1150](assets/demo.gif)

![Logo do ARA 1150](assets/logo.svg)

> Uma casa acolhedora para o dia: rotinas, lembretes genéricos gentis e
> tempo para pessoas — em letras grandes e amigáveis. Local, privado,
> trilíngue (EN/PT/ES).

Família **11xx · Pessoas, Cuidado & Bem-Estar**. Só biblioteca padrão do
Python 3, zero dependências, servidor só em `127.0.0.1:11500`. Nada sai
da sua máquina: sem nuvem, sem CDN, sem telemetria, sem conta.

## O que ele faz

Você descreve a rotina diária de uma pessoa idosa — horários de acordar
e dormir mais momentos com hora marcada (refeições, higiene, atividade
leve, tempo social, descanso, compromissos e lembretes de medicação
**genéricos**) — e ele monta:

- uma **linha do tempo** amigável para um dia da semana, em texto grande;
- os **próximos lembretes** a partir de um horário de referência
  ("em 30 minutos");
- a **cobertura** do dia num olhar (quantas refeições, momentos sociais,
  atividades…);
- **sugestões** gentis (menos de 3 refeições, nenhum momento social,
  nenhum descanso…);
- checagens de **intervalos longos** (4h+ sem nada planejado acordado) e
  de **aperto** (momentos a menos de 15 minutos um do outro).

A página web é uma **casa acolhedora** âmbar e verde escuro, com janelas
acesas, um cartão grande de "a seguir", caixas de "feito" salvas no
navegador e um formulário para adicionar um lembrete gentil ao dia.
Interface completa em inglês (padrão), português e espanhol, com
seletor visível e preferência salva.

**Só lembretes genéricos, de propósito:** campos como `dose`, `dosage`
ou `prescription` são recusados na hora. Um lembrete pode dizer
"lembrete da medicação da noite (como prescrito)" — o que tomar e
quanto é decisão só do profissional que prescreveu, nunca desta
ferramenta.

## Demonstração (determinística, offline, fictícia)

`./bin/ara1150 demo` usa uma rotina fictícia (Dona Lúcia, acordada das
07:00 às 22:00, 12 momentos) com data de referência 2026-12-17. Saída
real (resumida):

```text
ARA 1150 · Elder Companion — demo day (2026-12-17, fictional)
Dona Lúcia (fictional) · mon · awake 07:00–22:00 (15.0h) · 12 routine items
  ✓ 07:00  [wake] Wake up, open the curtains
  ✓ 07:30  [meal] Breakfast and morning medication reminder (as prescribed)
  · 09:30  [activity] Gentle walk in the garden, as tolerated
  ...
Next up: 09:30 Gentle walk in the garden, as tolerated (in 30 min)
```

`./bin/ara1150 demo --lang pt` (ou `es`) mostra o título em
português/espanhol; `--json` entrega a análise completa em JSON.

![Print do ARA 1150](assets/print.png)

![Gráfico do ARA 1150](assets/grafico.svg)

O gráfico (`assets/grafico.svg`) é gerado pelo próprio código
(`./bin/ara1150 grafico`) e é determinístico byte a byte.

## Como rodar

```sh
./bin/ara1150 demo                        # demonstração offline
./bin/ara1150 demo --lang pt              # título da demo em português
./bin/ara1150 plan exemplo/rotina.json    # analisar seu JSON de rotina
./bin/ara1150 grafico assets/grafico.svg
./bin/ara1150 serve                       # http://127.0.0.1:11500/
./bin/ara1150 --version
make check                                # testes + diff do gráfico + demo + exemplo
```

JSON de entrada: `{name?, wake, sleep, items: [{time "HH:MM", title,
category, days?}]}` com categorias `wake, meal, hygiene, activity,
social, rest, appointment, medication_reminder, other` — veja
`exemplo/rotina.json`.

## API local

| Rota | O quê |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1150","porta":11500}` |
| `GET /api/demo` | a análise de demonstração determinística em JSON |
| `POST /api/plan` | JSON da rotina (opcionalmente `{routine, day, now}`) → análise em JSON (400 se inválido, incluindo campos de dosagem) |

## Testes

`python3 -m unittest discover -s tests -v` — dia de demonstração,
sugestões/intervalos/aperto, recusa de campos de dosagem, validação,
filtro por dia da semana, paridade de chaves trilíngues, i18n embutido
+ seletor + inglês padrão, os 3 READMEs se linkando, endpoints HTTP e o
arquivo de exemplo. CI em ubuntu-24.04.

## Privacidade

Local e privado por desenho: escuta só em `127.0.0.1:11500`, só
biblioteca padrão, nenhuma requisição externa. As rotinas ficam na sua
máquina.

## Limites honestos

Isto organiza **só rotinas e lembretes genéricos**. Não define doses,
horários de medicação nem prescrições, não monitora a saúde, não
detecta quedas nem emergências, não chama ninguém, e **nunca substitui
família, cuidadores ou profissionais de saúde**. As sugestões de
atividade são genéricas ("conforme tolerado") — o que é seguro para uma
pessoa específica é decisão dela e dos profissionais de saúde dela.

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
