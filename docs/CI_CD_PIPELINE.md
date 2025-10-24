# CI/CD Pipeline for Supply Chain Optimization

This document describes the Continuous Integration and Continuous Deployment (CI/CD) pipeline implemented for the Supply Chain Optimization project.

## Pipeline Overview

The CI/CD pipeline is implemented using GitHub Actions and consists of several stages that ensure code quality, test coverage, security, and reliable deployment.

## Pipeline Stages

### 1. Code Quality Checks
- **Tools**: black, isort, flake8, mypy
- **Purpose**: Ensure consistent code formatting, import organization, linting, and type checking
- **Files checked**: All Python files in the repository

### 2. Unit Tests
- **Framework**: pytest
- **Coverage**: Unit tests for individual components
- **Reporting**: Code coverage reports uploaded to Codecov

### 3. Integration Tests
- **Framework**: pytest
- **Services**: PostgreSQL, Kafka, Zookeeper (provided as GitHub Actions services)
- **Coverage**: Tests that require interaction between multiple components

### 4. Docker Build and Test
- **Purpose**: Verify that Docker images can be built and containers can start successfully
- **Validation**: Docker Compose files are tested for correctness

### 5. Security Scanning
- **Tools**: safety, trivy
- **Purpose**: Scan dependencies for known vulnerabilities
- **Reporting**: Results uploaded to GitHub Security tab

### 6. Deployment Stages
- **Staging**: Automatic deployment to staging environment on push to main branch
- **Production**: Manual deployment to production environment (requires approval)

## GitHub Actions Workflow

The pipeline is defined in `.github/workflows/ci-cd.yml` and includes the following jobs:

1. **code-quality**: Runs code formatting, linting, and type checking
2. **unit-tests**: Runs unit tests with coverage reporting
3. **integration-tests**: Runs integration tests with required services
4. **docker-test**: Tests Docker image building and container startup
5. **deploy-staging**: Deploys to staging environment (automatic)
6. **deploy-production**: Deploys to production environment (manual)
7. **security-scan**: Scans for security vulnerabilities

## Local Development Commands

For local development, you can use the Makefile to run various tasks:

```bash
# Set up development environment
make setup

# Install dependencies
make install

# Run all tests
make test

# Run code quality checks
make lint
make format
make type-check

# Start development environment with Docker
make docker-dev

# Generate sample data
make data-gen

# Initialize Airflow
make airflow-init
```

## Testing Strategy

### Unit Tests
- Located in `tests/unit/`
- Test individual functions and classes in isolation
- Use mocking to isolate dependencies
- Focus on data structures, business logic, and utility functions

### Integration Tests
- Located in `tests/integration/`
- Test interactions between components
- Use real services (PostgreSQL, Kafka) via GitHub Actions services
- Focus on data flow, API interactions, and service integrations

### Test Coverage
- Target: 80%+ code coverage
- Measured using pytest-cov
- Reports uploaded to Codecov for tracking

## Security Checks

The pipeline includes automated security scanning:

1. **Dependency Scanning**: Check Python dependencies for known vulnerabilities
2. **Container Scanning**: Scan Docker images for security issues
3. **Static Analysis**: Analyze code for potential security issues

## Deployment Process

### Staging Deployment
- Triggered automatically on push to main branch
- Deploys to staging environment for testing
- Runs health checks to verify deployment

### Production Deployment
- Manual trigger required
- Requires approval from authorized team members
- Deploys to production environment
- Runs comprehensive health checks

## Environment Configuration

The pipeline uses GitHub Environments for deployment:

- **Staging**: Automatic deployments
- **Production**: Manual deployments with required approvals

Environment-specific secrets and configuration are stored in GitHub Secrets.

## Monitoring and Notifications

The pipeline includes:

- Slack notifications for build status
- Email notifications for failures
- GitHub Checks for pull requests
- Security alerts for vulnerability detection

## Customization

To customize the pipeline for your environment:

1. Update environment names in the workflow file
2. Configure deployment commands for your infrastructure
3. Add/remove security scanning tools as needed
4. Adjust test coverage thresholds
5. Modify code quality standards

## Troubleshooting

Common issues and solutions:

1. **Dependency Installation Failures**: Check requirements.txt for conflicting versions
2. **Test Failures**: Review test logs and ensure services are properly configured
3. **Docker Build Failures**: Verify Dockerfile and build context
4. **Security Scan Failures**: Update vulnerable dependencies
5. **Deployment Failures**: Check environment configuration and permissions

## Best Practices

1. **Keep tests fast**: Optimize test execution time
2. **Maintain high coverage**: Aim for 80%+ test coverage
3. **Fix issues quickly**: Address pipeline failures promptly
4. **Update dependencies regularly**: Keep dependencies up to date
5. **Monitor security alerts**: Respond to vulnerability notifications
6. **Document changes**: Update this document when pipeline changes