# Specification Quality Checklist: A senior strategy consultant at the owner's side

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-30
**Feature**: [spec.md](../spec.md)

## Content Quality

- [x] No implementation details (languages, frameworks, APIs), with the exception in note 1
- [x] Focused on user value and business needs
- [x] Written for non-technical stakeholders, with the exception in note 1
- [x] All mandatory sections completed

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain
- [ ] Requirements are testable and unambiguous (note 2)
- [ ] Success criteria are measurable (note 3)
- [x] Success criteria are technology-agnostic (no implementation details)
- [x] All acceptance scenarios are defined
- [x] Edge cases are identified
- [ ] Scope is clearly bounded (note 4)
- [x] Dependencies and assumptions identified

## Feature Readiness

- [ ] All functional requirements have clear acceptance criteria (note 5)
- [x] User scenarios cover primary flows
- [x] Feature meets measurable outcomes defined in Success Criteria
- [x] No implementation details leak into specification, with the exception in note 1

## Notes

1. The "Conflicts with Rules in Force" table names files, rules and one module. It has to, so that Fio can approve each change. The wording of the changes is left to the plan.
2. FR-011 ("weighed seriously") and FR-025 ("instructions it no longer needs") have no stated test. FR-021 takes the deck's argument from the recommendation, while US3 scenario 5 and FR-013 make the deck argue for the owner's choice when the owner decided against it. FR-005 limits every question to one that could change the advice or the board's decision, while FR-020 asks details only the requirements document needs.
3. SC-005 ("because of a script") cannot be measured from the case runs. SC-006 compares with v0.2.2, for which the spec names no recorded question count.
4. The spec does not say whether a review (`kind: review`, `core/review.md`), which replaces the elements of the categories, works the new way.
5. FR-016, FR-017, FR-021, FR-024, FR-025 and FR-026 have no acceptance scenario of their own.
