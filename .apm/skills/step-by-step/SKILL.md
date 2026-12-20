---
name: step-by-step
description: >-
  Use for any task with more than one step, when the agent should write out its
  steps one by one so that each step can be checked before and while it is
  carried out. Show the big picture first, then the small steps. Use a
  task-based list by default, and show a feature map only when the user asks
  for one.
---
# step-by-step

Version: 1.0 (2026-12-20)

## Purpose
This skill is for any task, including development work. The agent writes out the steps of the task one by one, in the order it will do them, so that each step can be checked and the agent knows it can carry that step out.

By default the plan is task based: a short big picture, followed by a numbered list of the steps of the task. Show a feature map only when the user asks for one.

## 1. Show the big picture first
Before the small steps, write the big picture of the task:

- **Goal:** what the finished task must achieve.
- **Definition of done:** the result that shows the whole task is finished.
- **Main parts:** the few larger parts the task breaks into, in the order they will be done.
- **Limits:** anything the task must not do, and anything it depends on.

Keep the big picture short enough to read before the step list.

## 2. Write the steps one by one
Under the big picture, list the steps in a numbered list, in the order they will be carried out.

Give each step these three parts:

1. **Action:** one small action the agent will carry out.
2. **Check:** how to tell that the step is done and correct. For example, a command to run and the output it should give, a file to open and what it should contain, or a condition that must be true.
3. **Depends on:** the earlier step that must pass first, or "none".

Rules for the steps:

- Put one action in each step. Split a step that contains more than one action.
- Write each action so it can be carried out as written, without guessing what it means.
- Make each check something that can be observed. "Looks good" is not a check.
- Include the steps that check the final result against the definition of done.
- If a step cannot yet be described or checked, write down what is unknown instead of writing a vague step.

## 3. Feature map, only when the user asks
When the user asks for a feature map, show the big picture as a feature map in place of the short big picture in section 1.

A feature map lists the features or parts of the work, says what each one does, and shows which parts depend on which other parts. It can be a diagram of those connections, followed by a table with one row per feature and the features it depends on.

After the feature map, still write the steps of the task one by one as in section 2. The feature map does not replace the step list.

When the user does not ask for a feature map, use the task-based big picture in section 1. This applies to development work too.

## 4. Carry out the steps in order
1. Carry out the current step.
2. Run its check.
3. Mark the step done only when its check passes, and keep the evidence from the check.
4. If the check fails, stay on that step. Find out why it failed, fix it, and run the check again.
5. Go to the next step only after the current step has passed.
6. If the work shows that a step is wrong or missing, update the written steps before continuing, and say what changed.

When every step has passed, check the result against the definition of done from the big picture.

## 5. Record the steps
Record the big picture, the step list, and the result of each check in the work ledger with the `work-ledger` skill, under the task's ID.

## Example of the task-based view

**Big picture**

- Goal: ...
- Definition of done: ...
- Main parts: ...
- Limits: ...

**Steps**

1. Action: ...
   Check: ...
   Depends on: none
2. Action: ...
   Check: ...
   Depends on: step 1

## Change log
- 1.0 (2026-12-20): first version. The agent writes the steps of a task one by one, each with a check, and shows the big picture first. The plan is task based by default, and a feature map is shown only when the user asks for one.
