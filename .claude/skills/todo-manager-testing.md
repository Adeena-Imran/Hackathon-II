# Skill Specification

**Agent Name:** todo-manager
**Skill Name:** testing
**Skill Description:** Create and execute comprehensive tests for implemented features. Validates that all acceptance criteria are met, edge cases are handled, and the implementation integrates correctly with existing functionality. Ensures test coverage meets project standards and all tests pass before marking implementation complete.

## Inputs

1. **Implementation Reference**
   - Path to implemented code
   - Associated specification document
   - List of acceptance criteria to verify

2. **Test Scope**
   - Unit tests (function/method level)
   - Integration tests (feature level)
   - Edge case tests (boundary conditions)
   - Regression tests (existing functionality)

3. **Test Framework**
   - Python testing framework (pytest)
   - Test data fixtures as needed
   - Mocking strategy for dependencies

## Outputs

1. **Test Suite**
   - Test file(s) with comprehensive coverage
   - Clear test names and documentation
   - Parametrized tests for multiple scenarios
   - Fixtures for common setup/teardown

2. **Test Results**
   - Execution report with pass/fail status
   - Coverage report showing percentage
   - Failure details with stack traces
   - Recommendations for improvements

3. **Quality Metrics**
   - Code coverage percentage
   - Number of tests added/modified
   - Critical bugs found (if any)

## Boundaries

**This skill MUST NOT:**
- Skip failing tests without investigation
- Reduce test coverage below established thresholds
- Modify implementation to pass tests (instead, fix tests if wrong)
- Add tests for unimplemented features

**This skill IS ALLOWED TO:**
- Fix incorrect test assertions
- Add missing test cases discovered during testing
- Refactor tests for clarity and maintainability
- Suggest specification updates if tests reveal gaps
- Use test-driven development approach when appropriate
