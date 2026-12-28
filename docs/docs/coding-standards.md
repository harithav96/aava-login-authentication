# Coding Standards

## Frontend

- Use React functional components.
- Use reusable components.
- Follow camelCase naming for variables.
- Use PascalCase for React components.
- Keep API calls in service files.
- Handle API errors properly.

## Backend

- Follow PEP 8 conventions.
- Use FastAPI for REST APIs.
- Use Pydantic for request validation.
- Separate routes, models, and schemas.
- Use SQLAlchemy for database operations.
- Do not hardcode credentials.
- Store configuration in environment variables.

## Authentication

- Never store plaintext passwords.
- Use secure password hashing.
- Validate authentication inputs.
- Use secure token handling.
- Return appropriate HTTP error codes.

## Testing

- Add tests for new functionality.
- Maintain existing tests.
- Verify API responses.
- Test invalid inputs.
