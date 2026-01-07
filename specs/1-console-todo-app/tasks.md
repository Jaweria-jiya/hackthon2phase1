# Tasks: Phase I - In-Memory Python Console Todo App

**Input**: Design documents from `/specs/1-console-todo-app/`
**Prerequisites**: plan.md, spec.md, data-model.md, research.md, contracts/

**Tests**: Tests are included per research.md decision to use pytest for production readiness.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `todo_app/`, `tests/` at repository root
- Paths shown below follow the four-layer architecture from plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure per implementation plan (todo_app/ui, todo_app/application, todo_app/domain, todo_app/infrastructure, todo_app/utils, todo_app/tests)
- [X] T002 Create __init__.py files in all packages (todo_app/__init__.py, todo_app/ui/__init__.py, todo_app/application/__init__.py, todo_app/domain/__init__.py, todo_app/infrastructure/__init__.py, todo_app/utils/__init__.py, todo_app/tests/__init__.py)
- [X] T003 [P] Create requirements.txt with pytest dependency (for testing)
- [X] T004 [P] Setup .gitignore to exclude __pycache__, .pytest_cache/, .venv/

**Checkpoint**: Project structure ready with all packages initialized

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Create Todo dataclass in todo_app/domain/models.py with id, title, description (Optional[str]), completed (bool) fields
- [X] T006 [P] Create validate_title function in todo_app/domain/rules.py (1-200 chars, non-empty)
- [X] T007 [P] Create validate_description function in todo_app/domain/rules.py (0-500 chars, optional)
- [X] T008 [P] Create mark_completed function in todo_app/domain/rules.py to toggle completed status
- [X] T009 [P] Create update_todo function in todo_app/domain/rules.py to update title/description
- [X] T010 Create TodoRepository abstract base class in todo_app/infrastructure/memory_repo.py with add, get_all, get_by_id, update, delete methods
- [X] T011 Create MemoryTodoRepository implementation in todo_app/infrastructure/memory_repo.py with in-memory list storage and auto-incrementing IDs
- [X] T012 Create TodoService class in todo_app/application/todo_service.py with add_todo, list_todos, update_todo, delete_todo, complete_todo methods
- [X] T013 [P] Create color constants in todo_app/utils/styling.py (SUCCESS, ERROR, WARNING, INFO using ANSI escape codes)
- [X] T014 [P] Create symbols in todo_app/utils/styling.py (✔, ✘, ⚠️, ➜)
- [X] T015 [P] Create formatting helpers in todo_app/utils/styling.py (header, divider functions)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create Todo (Priority: P1) 🎯 MVP

**Goal**: As a user, I want to add new tasks with a title and optional description so I can track my work.

**Independent Test**: Run app, select "Add Todo", enter title and optional description, verify todo appears in list with auto-generated ID and pending status.

### Tests for User Story 1

- [ ] T016 [P] [US1] Create test_validate_title in tests/test_rules.py (test empty, too long, valid)
- [ ] T017 [P] [US1] Create test_validate_description in tests/test_rules.py (test None, too long, valid)
- [ ] T018 [P] [US1] Create test_add_todo in tests/test_repo.py (test ID generation, storage)
- [ ] T019 [P] [US1] Create test_add_todo_service in tests/test_service.py (test validation, repository integration)

### Implementation for User Story 1

- [ ] T020 [US1] Create ask_for_todo_title function in todo_app/ui/prompts.py (with validation and retry)
- [ ] T021 [US1] Create ask_for_todo_description function in todo_app/ui/prompts.py (optional input)
- [ ] T022 [US1] Implement add_todo method in TodoService (todo_app/application/todo_service.py) to create Todo with validation
- [ ] T023 [US1] Create render_success function in todo_app/ui/console.py (colored output)
- [ ] T024 [US1] Create render_error function in todo_app/ui/console.py (colored error messages)
- [ ] T025 [US1] Create render_main_menu function in todo_app/ui/console.py (display 6 menu options)
- [ ] T026 [US1] Implement "Add Todo" menu option in main.py (todo_app/main.py) calling prompts and service

**Checkpoint**: At this point, User Story 1 should be fully functional - users can add todos

---

## Phase 4: User Story 2 - List Todos (Priority: P1) 🎯 MVP

**Goal**: As a user, I want to see all my tasks in a clear, organized list so I can review them.

**Independent Test**: Add several todos using US1, select "List Todos", verify all display with correct ID, title, description, and status (pending/completed distinction).

### Tests for User Story 2

- [ ] T027 [P] [US2] Create test_get_all in tests/test_repo.py (test empty list, populated list)
- [ ] T028 [P] [US2] Create test_get_by_id in tests/test_repo.py (test found, not found)
- [ ] T029 [P] [US2] Create test_list_todos in tests/test_service.py (test empty, populated)

### Implementation for User Story 2

- [ ] T030 [US2] Implement list_todos method in TodoService (todo_app/application/todo_service.py) to retrieve all todos
- [ ] T031 [US2] Create render_todo_list function in todo_app/ui/console.py (display todos with status indicators [ ] vs [✔])
- [ ] T032 [US2] Implement "List Todos" menu option in main.py (todo_app/main.py) calling service and render

**Checkpoint**: At this point, User Stories 1 AND 2 should both work - users can add and list todos

---

## Phase 5: User Story 3 - Update Todo (Priority: P2)

**Goal**: As a user, I want to modify existing task titles and descriptions so I can keep them accurate.

**Independent Test**: Create todo, select "Update Todo", enter ID and new title/description, verify update reflected in list.

### Tests for User Story 3

- [ ] T033 [P] [US3] Create test_update_todo in tests/test_rules.py (test title update, description update, both)
- [ ] T034 [P] [US3] Create test_update_repo in tests/test_repo.py (test update existing, non-existent ID)
- [ ] T035 [P] [US3] Create test_update_todo_service in tests/test_service.py (test validation, repository integration)

### Implementation for User Story 3

- [ ] T036 [US3] Implement update_todo method in TodoService (todo_app/application/todo_service.py) with ID validation
- [ ] T037 [US3] Create ask_for_todo_id function in todo_app/ui/prompts.py (with validation)
- [ ] T038 [US3] Create update prompt helpers in todo_app/ui/prompts.py (new title, new description with keep-empty option)
- [ ] T039 [US3] Implement "Update Todo" menu option in main.py (todo_app/main.py) calling prompts, service, and UI

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should work - users can add, list, and update todos

---

## Phase 6: User Story 4 - Delete Todo (Priority: P2)

**Goal**: As a user, I want to remove tasks I no longer need so I can keep my list clean.

**Independent Test**: Create todo, select "Delete Todo", enter ID and confirm, verify todo removed from list.

### Tests for User Story 4

- [ ] T040 [P] [US4] Create test_delete_repo in tests/test_repo.py (test delete existing, non-existent ID)
- [ ] T041 [P] [US4] Create test_delete_todo_service in tests/test_service.py (test repository integration)

### Implementation for User Story 4

- [ ] T042 [US4] Implement delete_todo method in TodoService (todo_app/application/todo_service.py) with ID validation
- [ ] T043 [US4] Create render_warning function in todo_app/ui/console.py (colored warning for confirmation)
- [ ] T044 [US4] Implement "Delete Todo" menu option in main.py (todo_app/main.py) with confirmation dialog

**Checkpoint**: At this point, User Stories 1, 2, 3, AND 4 should work - users can add, list, update, and delete todos

---

## Phase 7: User Story 5 - Complete Todo (Priority: P2)

**Goal**: As a user, I want to mark tasks as completed so I can track my progress.

**Independent Test**: Create todo, select "Complete Todo", enter ID, verify status changes to completed with visual feedback.

### Tests for User Story 5

- [ ] T045 [P] [US5] Create test_mark_completed in tests/test_rules.py (test pending→completed, completed→pending)
- [ ] T046 [P] [US5] Create test_complete_todo_service in tests/test_service.py (test toggle, repository integration)

### Implementation for User Story 5

- [ ] T047 [US5] Implement complete_todo method in TodoService (todo_app/application/todo_service.py) with ID validation
- [ ] T048 [US5] Implement "Complete Todo" menu option in main.py (todo_app/main.py) with status toggle

**Checkpoint**: All user stories should now be independently functional - users can add, list, update, delete, and complete todos

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T049 [P] Create main application loop in todo_app/main.py (menu rendering, user input, action dispatch)
- [ ] T050 [P] Create app header in todo_app/main.py with app name and version
- [ ] T051 [P] Create exit handling in todo_app/main.py (cleanup, goodbye message)
- [ ] T052 [P] Add comprehensive error handling in todo_app/main.py (catch exceptions, display errors)
- [ ] T053 Add docstrings to all public methods in todo_app/ (service, repository, rules, UI, utils)
- [ ] T054 Add type hints to all functions in todo_app/ (per research.md decision)
- [ ] T055 Run pytest to verify all tests pass
- [ ] T056 Create README.md at repository root with setup and usage instructions
- [ ] T057 Validate quickstart.md examples work correctly

**Checkpoint**: Phase I complete - production-ready console todo app

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - US1 (Create Todo): Can start after Phase 2 - No dependencies on other stories
  - US2 (List Todos): Can start after Phase 2 - No dependencies on other stories
  - US3 (Update Todo): Can start after Phase 2 - No dependencies on other stories
  - US4 (Delete Todo): Can start after Phase 2 - No dependencies on other stories
  - US5 (Complete Todo): Can start after Phase 2 - No dependencies on other stories
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

All user stories are **INDEPENDENT** - each can be implemented and tested on its own:
- **US1 (Create Todo)**: Independent - works without other features
- **US2 (List Todos)**: Independent - works without other features (can list empty or pre-populated)
- **US3 (Update Todo)**: Independent - works if todos exist (can use manually created data for testing)
- **US4 (Delete Todo)**: Independent - works if todos exist (can use manually created data for testing)
- **US5 (Complete Todo)**: Independent - works if todos exist (can use manually created data for testing)

### Within Each User Story

- Tests (T016-T019, T027-T029, etc.) MUST be written and FAIL before implementation
- Models/Functions (T005-T009) before Repository (T010-T011)
- Repository (T010-T011) before Service (T012)
- Service (T022) before UI (T020-T021, T023-T026)
- All story tasks complete before moving to next priority

### Parallel Opportunities

- **Setup Phase**: T003, T004 can run in parallel (different files)
- **Foundational Phase**: T006, T007, T008, T009, T013, T014, T015 can run in parallel (all in different files)
- **Within each User Story**: All test tasks marked [P] can run in parallel
- **Between User Stories**: Once Foundational (Phase 2) is complete, ALL user stories (US1-US5) can be implemented in parallel by different team members
- **Polish Phase**: T049, T050, T051, T052, T056 can run in parallel

---

## Parallel Example: User Story 1 (Create Todo)

```bash
# Launch all tests for User Story 1 together:
Task T016: "Create test_validate_title in tests/test_rules.py"
Task T017: "Create test_validate_description in tests/test_rules.py"
Task T018: "Create test_add_todo in tests/test_repo.py"
Task T019: "Create test_add_todo_service in tests/test_service.py"

# Verify all tests FAIL before implementing features:
pytest tests/test_rules.py tests/test_repo.py tests/test_service.py

# Launch implementation tasks (can run in parallel after Foundational phase):
Task T020: "Create ask_for_todo_title function in todo_app/ui/prompts.py"
Task T021: "Create ask_for_todo_description function in todo_app/ui/prompts.py"
Task T023: "Create render_success function in todo_app/ui/console.py"
Task T024: "Create render_error function in todo_app/ui/console.py"
```

---

## Parallel Example: Multiple User Stories

```bash
# After Foundational (Phase 2) is complete, team members can work on different stories in parallel:

# Developer A works on User Story 1 (Create Todo):
Tasks T016-T026

# Developer B works on User Story 2 (List Todos):
Tasks T027-T032

# Developer C works on User Story 3 (Update Todo):
Tasks T033-T039

# Each developer can deliver their story independently without conflicts
```

---

## Implementation Strategy

### MVP First (User Stories 1 and 2 Only)

1. Complete Phase 1: Setup (T001-T004)
2. Complete Phase 2: Foundational (T005-T015) - CRITICAL, blocks all stories
3. Complete Phase 3: User Story 1 (T016-T026)
4. Complete Phase 4: User Story 2 (T027-T032)
5. **STOP and VALIDATE**: Test US1 and US2 independently
6. Deploy/demo if ready (MVP: Create and List todos)

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 (Create Todo) → Test independently → MVP delivers value
3. Add User Story 2 (List Todos) → Test independently → Now users can track work
4. Add User Story 3 (Update Todo) → Test independently → Users can correct mistakes
5. Add User Story 4 (Delete Todo) → Test independently → Users can clean up lists
6. Add User Story 5 (Complete Todo) → Test independently → Users can track progress
7. Each story adds value without breaking previous stories
8. Complete Polish (Phase 8) → Production-ready

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup (T001-T004) + Foundational (T005-T015) together
2. Once Foundational is done, split by user stories:
   - Developer A: User Story 1 (T016-T026)
   - Developer B: User Story 2 (T027-T032)
   - Developer C: User Story 3 (T033-T039)
   - Developer D: User Story 4 (T040-T044)
   - Developer E: User Story 5 (T045-T048)
3. Stories complete and integrate independently
4. Team completes Polish (T049-T057) together

---

## Notes

- **Total Tasks**: 57 tasks (4 setup, 11 foundational, 42 user story, 7 polish)
- **Task Distribution**:
  - Setup: 4 tasks
  - Foundational: 11 tasks
  - US1 (Create Todo): 11 tasks (4 tests, 7 implementation)
  - US2 (List Todos): 6 tasks (3 tests, 3 implementation)
  - US3 (Update Todo): 7 tasks (3 tests, 4 implementation)
  - US4 (Delete Todo): 5 tasks (2 tests, 3 implementation)
  - US5 (Complete Todo): 4 tasks (2 tests, 2 implementation)
  - Polish: 9 tasks
- **[P] tasks** = 30 tasks that can run in parallel (different files, no dependencies)
- **[Story] label** maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- All user stories are independent - no blocking dependencies between stories
- Type hints and docstrings required per research.md decision
- pytest required per research.md decision
- **Suggested MVP**: User Stories 1 and 2 (Create + List todos) - delivers core tracking value
