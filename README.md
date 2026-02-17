# Reflective Loop

**A minimal reflective control loop for LLM-based agents.**

---

## What this is

This repository explores a simple idea:

> An agent should explicitly decide **what phase it is in** —  
> planning, executing, or finishing — on every iteration.

Instead of hardcoded pipelines, step limits, or external heuristics,  
the agent governs its own progression through a small reflective loop.

This is not a framework.  
It’s a **control primitive**.

---

## The reflective loop

The loop has exactly three decisions:

- **plan** — think about what to do next  
- **execute** — perform an action  
- **finish** — stop  

On each iteration, the LLM must choose **one and only one** of these.

The loop only terminates when the agent explicitly returns `finish`.

This gives the agent bounded autonomy:

- it can continue when work is incomplete  
- replan when execution fails  
- stop when the goal is satisfied  

Without relying on step counters or timeouts.

---

## Why this exists

Most agent systems today use fixed pipelines:

think → act → respond


Those pipelines decide *for* the agent when to move on.

The reflective loop moves that decision **inside the model**.

The result is:

- intentional stopping  
- natural re-planning  
- simpler control logic  
- observable, debuggable behavior  

---

## What this is not

- Not a production agent framework  
- Not a tool orchestration system  
- Not a memory solution  
- Not a multi-agent setup  

Those can be built **on top of** this loop.

---

## Minimal example

A minimal runnable example is included to demonstrate the loop in isolation:

```bash
python reflective_loop.py

