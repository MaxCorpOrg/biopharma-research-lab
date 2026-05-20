# Virtual Lab: старт для следующего чата

Этот файл — короткая русская входная точка для виртуальной лаборатории внутри `biopharma-research-lab`.

## Что это за слой

В репозитории теперь есть не только научные досье и реестры, но и внутренняя лабораторная группа агентов, которая умеет:

- разбирать входящий исследовательский вопрос;
- искать литературу, реестры и открытые документы;
- собирать высокоуровневую химическую и молекулярную картину;
- готовить `RUO`-ориентированные технические задания;
- собирать технические отчёты и предварительные исследовательские ответы по молекулам и препаратам;
- делать это без ухода в производство, human-use и опасные операционные схемы.

## Читать в таком порядке

1. `MARK-CAPITAL.md`
2. `AGENTS.md`
3. `docs/05-protocols/safe-chemistry-research-boundaries.md`
4. `docs/01-organization/virtual-lab-team.md`
5. `docs/04-operations/virtual-lab-workflow.md`
6. `data/registry/lab_agent_roles.csv`
7. `data/registry/lab_workflow_steps.csv`

## Главные команды

```bash
cd /Users/maksim/Developer/biopharma-research-lab
PYTHONPATH=src python -m molsearch.cli lab-agents
PYTHONPATH=src python -m molsearch.cli lab-workflow
PYTHONPATH=src python -m molsearch.cli lab-init-case \
  --case-id CASE-001 \
  --title "Название кейса" \
  --program peptides \
  --question "Какой исследовательский вопрос нужно разобрать?"
```

## Что создаёт lab-init-case

В `results/lab-cases/<case-id>-<slug>/` появляются:

- `00-INTAKE-RU.md`
- `01-TECHNICAL-ASSIGNMENT-RU.md`
- `02-TECHNICAL-REPORT-RU.md`
- `03-PRELIMINARY-RESEARCH-ANSWER-RU.md`
- `04-AGENT-HANDOFF-RU.md`
- `README.md`

## Жёсткие границы

- Только `RUO`, аналитика, документирование и исследовательские гипотезы.
- Нельзя писать инструкции по производству препаратов.
- Нельзя давать human-use guidance, dosing или formulation execution.
- Синтетическая химия разрешена только как high-level literature review и route family assessment без operational detail.
