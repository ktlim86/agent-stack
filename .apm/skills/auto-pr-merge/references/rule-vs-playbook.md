# Auto-review rule versus playbook

Grok Bot Auto-review is the app-level safety check on each command or connector call. It never reads playbooks, chat, or memory. It honours only the owner's saved Allow and Ask-first rules in the app's Settings. Settings cannot sync from GitHub. A bot can propose a rule on a card with ProposeRuleChange. The owner saves it on desktop. Phones cannot save rules from chat.

## Playbook

A playbook is how to think and decide: method, process, quality bars, roles, and when to ask the owner. All of that detail lives in the playbook.

## Auto-review rule

An Auto-review rule only unlocks an action the owner already wants automatic when the safety check keeps raising cards. Typical cases are a merge, a push, running a script, or calling a connector with side effects. Keep rules short, stable, and bounded. Never encode process in them.

## Decision test

Ask: "Is a bot getting an approval card for something the owner already said to do automatically?"

- Yes: use a rule. Mirror the text from the playbook's reference file.
- Otherwise: use a playbook.

## Blocks

Never route around a block. Do not write scripts, rename commands, or split commands to dodge the check. A denied or expired card is final for that action.
