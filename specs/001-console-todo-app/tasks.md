# Tasks: Console Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan
- [X] T002 Initialize Python project with standard library dependencies only
- [X] T003 [P] Create src directory structure: models/, services/, cli/, lib/
- [X] T004 [P] Create tests directory structure: unit/, integration/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T005 Create TodoItem model in src/models/todo_item.py
- [X] T006 [P] Create validators module in src/lib/validators.py
- [X] T007 Create TodoService in src/services/todo_service.py (basic skeleton)
- [X] T008 Configure error handling and logging infrastructure in src/lib/errors.py
- [X] T009 Setup in-memory storage mechanism in src/services/todo_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Todo Item (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items with title and optional description through the console interface

**Independent Test**: The user can successfully add a new todo item with a title and optional description through the console interface. The system validates the input and stores the item in memory.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T010 [P] [US1] Unit test for TodoItem creation in tests/unit/test_todo_item.py
- [X] T011 [P] [US1] Contract test for add todo functionality in tests/unit/test_todo_service.py

### Implementation for User Story 1

- [X] T012 [P] [US1] Enhance TodoItem model with validation in src/models/todo_item.py
- [X] T013 [US1] Implement add_item method in TodoService in src/services/todo_service.py
- [X] T014 [US1] Implement input validation for add todo in src/lib/validators.py
- [X] T015 [US1] Create CLI function for adding todo in src/cli/main.py
- [X] T016 [US1] Add menu option for adding todo in src/cli/main.py
- [X] T017 [US1] Add error handling for invalid input in src/cli/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Todo Items (Priority: P1)

**Goal**: Allow users to view all their todo items with titles, descriptions, and completion status through the console interface

**Independent Test**: The user can view a list of all their todo items with titles, descriptions, and completion status through the console interface.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T018 [P] [US2] Unit test for viewing all todos in tests/unit/test_todo_service.py
- [X] T019 [P] [US2] Integration test for viewing todos in tests/integration/test_cli_flow.py

### Implementation for User Story 2

- [X] T020 [P] [US2] Implement get_all_items method in TodoService in src/services/todo_service.py
- [X] T021 [US2] Create CLI function for viewing all todos in src/cli/main.py
- [X] T022 [US2] Add menu option for viewing todos in src/cli/main.py
- [X] T023 [US2] Implement formatted display of todos in src/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Existing Todo Item (Priority: P2)

**Goal**: Allow users to select an existing todo item and update its properties (title, description, completion status) through the console interface

**Independent Test**: The user can select an existing todo item and update its properties (title, description, completion status) through the console interface.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T024 [P] [US3] Unit test for updating todo in tests/unit/test_todo_service.py
- [X] T025 [P] [US3] Integration test for update flow in tests/integration/test_cli_flow.py

### Implementation for User Story 3

- [X] T026 [P] [US3] Implement update_item method in TodoService in src/services/todo_service.py
- [X] T027 [US3] Create CLI function for updating todo in src/cli/main.py
- [X] T028 [US3] Add menu option for updating todo in src/cli/main.py
- [X] T029 [US3] Add validation for update operations in src/lib/validators.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Todo Item (Priority: P2)

**Goal**: Allow users to select an existing todo item and delete it from the application through the console interface

**Independent Test**: The user can select an existing todo item and delete it from the application through the console interface.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T030 [P] [US4] Unit test for deleting todo in tests/unit/test_todo_service.py
- [X] T031 [P] [US4] Integration test for delete flow in tests/integration/test_cli_flow.py

### Implementation for User Story 4

- [X] T032 [P] [US4] Implement delete_item method in TodoService in src/services/todo_service.py
- [X] T033 [US4] Create CLI function for deleting todo in src/cli/main.py
- [X] T034 [US4] Add menu option for deleting todo in src/cli/main.py
- [X] T035 [US4] Add confirmation prompt for deletion in src/cli/main.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Input Validation and Error Handling (Priority: P3)

**Goal**: Ensure the system validates user input and displays appropriate error messages when invalid data is entered or when errors occur

**Independent Test**: The system validates user input and displays appropriate error messages when invalid data is entered or when errors occur.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [X] T036 [P] [US5] Unit test for input validation in tests/unit/test_validators.py
- [X] T037 [P] [US5] Error handling tests in tests/unit/test_todo_service.py

### Implementation for User Story 5

- [X] T038 [P] [US5] Enhance validators module with comprehensive validation in src/lib/validators.py
- [X] T039 [US5] Implement comprehensive error handling in TodoService in src/services/todo_service.py
- [X] T040 [US5] Add error messages for all user interactions in src/cli/main.py
- [X] T041 [US5] Implement graceful error handling in CLI interface in src/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T042 [P] Documentation updates in README.md
- [X] T043 Code cleanup and refactoring
- [X] T044 Performance optimization for large todo lists
- [X] T045 [P] Additional unit tests in tests/unit/
- [X] T046 Security hardening
- [X] T047 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - Integrates with all other stories for comprehensive error handling

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for TodoItem creation in tests/unit/test_todo_item.py"
Task: "Contract test for add todo functionality in tests/unit/test_todo_service.py"

# Launch all implementation tasks for User Story 1 together:
Task: "Enhance TodoItem model with validation in src/models/todo_item.py"
Task: "Implement add_item method in TodoService in src/services/todo_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence