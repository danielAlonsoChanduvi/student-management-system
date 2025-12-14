# Functional Requirements

This small CLI project is an in-memory Student Management System. Below are concise functional requirements and acceptance criteria describing current behavior and expected behavior.

## Core Features

- **Add Student:**
  - Input: `dni` (unique, required), `lastname` (required), `name` (optional), `age` (optional).
  - Behavior: Reject if `dni` already exists; show confirmation on success.

- **Remove Student:**
  - Input: `dni`.
  - Behavior: Remove matching student or show "not found" message.

- **Edit Student:**
  - Input: `dni` to select student; then optional new `lastname`, `name`, `age` (enter to keep current).
  - Behavior: Update only the provided fields; confirm success or show "not found".

- **List Students:**
  - Behavior: Display all students with index and total count; show "no students" if empty.

- **Find by DNI:**
  - Input: `dni`.
  - Behavior: Display single student or "not found".

- **Find by Lastname:**
  - Input: `lastname`.
  - Behavior: Case-insensitive search; list all matches with count.

## User Interaction / CLI

- Interactive menu (options 1–7) that loops until Exit.
- Preloads three example students on start.
- Validates required fields and shows helpful messages; handles keyboard interrupt gracefully.

## Non-functional / Current Limitations

- **In-memory only:** No persistence — all data is lost when program exits.
- **Known minor issues:** Some typos and minor input handling problems (e.g., optional integer input handling and a mismatch in `Student` constructor arguments) that can be improved.

## Acceptance Criteria

- Each operation (add/edit/remove/find/list) prints a clear success/failure message.
- Adding a student with an existing `dni` must be rejected.
- Searching by `lastname` is case-insensitive.

---

Notes: If you want, I can fix the minor bugs, add unit tests, or implement JSON persistence to save/load students between runs.
