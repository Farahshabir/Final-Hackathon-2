# Tasks: Intermediate-Level Python Console Todo App

**Input**: Design documents from `/specs/001-intermediate-todo-enhancements/`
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

- [X] T005 [P] Create PriorityEnum and TagEnum in src/models/todo_item.py
- [X] T006 [P] Enhance TodoItem model with priority and tags in src/models/todo_item.py
- [X] T007 [P] Create validators module for priority and tag validation in src/lib/validators.py
- [X] T008 Configure error handling and logging infrastructure in src/lib/errors.py
- [X] T009 Enhance TodoService with search, filter, and sort methods in src/services/todo_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Todo with Priority and Tags (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items with priority level and tags to better organize and prioritize tasks

**Independent Test**: The user can successfully add a new todo item with title, optional description, priority level (High/Medium/Low), and tags (Work/Home/Personal) through the console interface. The system validates the input and stores the item in memory with all attributes.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T010 [P] [US1] Unit test for TodoItem creation with priority and tags in tests/unit/test_todo_item.py
- [X] T011 [P] [US1] Contract test for add todo functionality with priority and tags in tests/unit/test_todo_service.py

### Implementation for User Story 1

- [X] T012 [P] [US1] Enhance TodoItem model validation for priority and tags in src/models/todo_item.py
- [X] T013 [US1] Implement add_item method with priority and tags in TodoService in src/services/todo_service.py
- [X] T014 [US1] Implement input validation for priority and tags in src/lib/validators.py
- [X] T015 [US1] Create CLI function for adding todo with priority and tags in src/cli/main.py
- [X] T016 [US1] Add menu option for adding todo with priority and tags in src/cli/main.py
- [X] T017 [US1] Add error handling for invalid priority and tag input in src/cli/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Search Todos by Keyword (Priority: P1)

**Goal**: Allow users to search for todos by keyword so that they can quickly find specific tasks among many

**Independent Test**: The user can enter a search keyword and see all todos that contain the keyword in their title or description.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T018 [P] [US2] Unit test for searching todos by keyword in tests/unit/test_todo_service.py
- [X] T019 [P] [US2] Integration test for searching todos in tests/integration/test_cli_flow.py

### Implementation for User Story 2

- [X] T020 [P] [US2] Implement search_items method in TodoService in src/services/todo_service.py
- [X] T021 [US2] Create CLI function for searching todos in src/cli/main.py
- [X] T022 [US2] Add menu option for searching todos in src/cli/main.py
- [X] T023 [US2] Implement formatted display of search results in src/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Filter Todos by Status, Priority, or Tags (Priority: P2)

**Goal**: Allow users to filter todos by status, priority, or tags so that they can focus on specific subsets of tasks

**Independent Test**: The user can select filtering criteria (status, priority, or tags) and see only the todos that match those criteria.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T024 [P] [US3] Unit test for filtering todos by status/priority/tags in tests/unit/test_todo_service.py
- [X] T025 [P] [US3] Integration test for filtering flow in tests/integration/test_cli_flow.py

### Implementation for User Story 3

- [X] T026 [P] [US3] Implement filter_by_priority, filter_by_status, and filter_by_tags methods in TodoService in src/services/todo_service.py
- [X] T027 [US3] Create CLI function for filtering todos in src/cli/main.py
- [X] T028 [US3] Add menu option for filtering todos in src/cli/main.py
- [X] T029 [US3] Add validation for filter operations in src/lib/validators.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Sort Todos by Various Criteria (Priority: P2)

**Goal**: Allow users to sort todos by due date, priority, or alphabetically so that they can organize them in a way that makes sense for their workflow

**Independent Test**: The user can select a sorting criterion (due date, priority, or alphabetical) and see the todos rearranged according to that criterion.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T030 [P] [US4] Unit test for sorting todos by various criteria in tests/unit/test_todo_service.py
- [X] T031 [P] [US4] Integration test for sorting flow in tests/integration/test_cli_flow.py

### Implementation for User Story 4

- [X] T032 [P] [US4] Implement sort_by_priority, sort_by_date, and sort_alphabetically methods in TodoService in src/services/todo_service.py
- [X] T033 [US4] Create CLI function for sorting todos in src/cli/main.py
- [X] T034 [US4] Add menu option for sorting todos in src/cli/main.py
- [X] T035 [US4] Implement formatted display of sorted results in src/cli/main.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Update Todo Priority and Tags (Priority: P3)

**Goal**: Allow users to update the priority and tags of existing todos so that they can adjust their importance and categorization as needed

**Independent Test**: The user can select an existing todo and modify its priority level or tags through the console interface.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [X] T036 [P] [US5] Unit test for updating todo priority and tags in tests/unit/test_todo_service.py
- [X] T037 [P] [US5] Error handling tests for invalid priority/tag updates in tests/unit/test_todo_service.py

### Implementation for User Story 5

- [X] T038 [P] [US5] Enhance update_item method in TodoService to handle priority and tags in src/services/todo_service.py
- [X] T039 [US5] Create CLI function for updating todo priority and tags in src/cli/main.py
- [X] T040 [US5] Add menu option for updating todo priority and tags in src/cli/main.py
- [X] T041 [US5] Add validation for priority and tag updates in src/lib/validators.py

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
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - Integrates with all other stories for comprehensive updates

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
Task: "Unit test for TodoItem creation with priority and tags in tests/unit/test_todo_item.py"
Task: "Contract test for add todo functionality with priority and tags in tests/unit/test_todo_service.py"

# Launch all implementation tasks for User Story 1 together:
Task: "Enhance TodoItem model validation for priority and tags in src/models/todo_item.py"
Task: "Implement add_item method with priority and tags in TodoService in src/services/todo_service.py"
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