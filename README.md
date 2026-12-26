# MASTER-WORKSPACE

A practical learning and software-development workspace built around Dr. Chuck's *Master Programmer* learning philosophy.

- **Approach:** Integrated learning
- **Starting point:** Python for Everybody (PY4E)
**First application for practical transfer:** DropaLink

## Guiding principle

Learn the fundamentals, write the code, explain it, debug it, and then apply the idea in a real system. AI may assist with explanations, reviews and debugging, but it must not replace your understanding or independent attempts.

## Workspace map

- `00-START-HERE` — operating instructions and templates.
- `01-LEARNING` — course material, notes, exercises and progress.
- `02-PROGRAMMING-LAB` — experiments and independent practice.
- `03-SYSTEM-ARCHITECTURE` — reusable design knowledge.
- `04-APPLICATIONS` — actual software projects.
- `05-REFERENCE-LIBRARY` — concise technical references and links.
- `06-PORTFOLIO-AND-EVIDENCE` — work that demonstrates capability.
- `07-ADMIN-AND-PLANNING` — plans, logs and milestones.

## First course

PY4E official site: https://www.py4e.com/

Use the course's current sequence and assignment instructions as the source of truth. The tracker is a personal planning aid, not a replacement for the official course.

## The learning loop

1. Preview the topic and write down what you expect to learn.
2. Watch/read the official lesson.
3. Make your own notes in plain language.
4. Attempt the exercise without looking at a solution.
5. Test, debug and explain the final code.
6. Record evidence and remaining questions.
7. Apply the concept to a small DropaLink experiment only when the foundation is understood.
8. Review after a few days and solve a similar problem from memory.

## Definition of done for a lesson

A lesson is not complete just because it was watched. Mark it complete when you can:
- explain the central concept without copying the lecture;
- write or modify a small working example;
- identify and fix at least one mistake or explain what you tested;
- record the exercise/evidence location;
- state one question or next step, if any.

## Important separation

Keep course exercises separate from production application code. Transfer a concept into DropaLink through a small, deliberate experiment; do not paste untested course code into the application.

## Daily Git routine

This workspace is the home for learning notes, plans, and application documentation. Existing repositories under `01-LEARNING/DR-CHUCK/Programs` and `Projects` keep their own Git history and remotes; update and push those from their own folders.

At the end of a session, review and push only the files you intend to share:

```powershell
git status --short
git add -A
git diff --cached
git diff --cached --check
git commit -m "Learning: record YYYY-MM-DD progress"
git push
```

Check the staged diff before committing. The workspace ignores existing project repositories and downloaded PY4E/PG4E slides and videos.

## Suggested weekly rhythm

- 3–4 focused study sessions: lecture, reading and notes.
- 2 practice sessions: exercises and independent variations.
- 1 review session: explain concepts, revisit errors and update tracker.
- Keep sessions realistic; consistency matters more than rushing.

## First actions

1. Open `01-LEARNING/DR-CHUCK/00-ROADMAP/LEARNING-ROADMAP.md`.
2. Open `00-START-HERE/LEARNING-WORKFLOW.md`.
3. Update `01-LEARNING/DR-CHUCK/00-ROADMAP/LEARNING-TRACKER.xlsx`.
4. Begin with the first PY4E topic in the official course sequence.
