# Contributing to NyayMitra

Thank you for your interest in contributing to NyayMitra! We welcome contributions from everyone.

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the work, not the person
- Help others succeed

## Getting Started

1. **Fork** the repository
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/yourusername/NyayMitra.git
   cd NyayMitra
   ```
3. **Create** a feature branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Setup

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-dev.txt  # For development tools
cp .env.example .env
# Edit .env with your API keys
```

### Mobile
```bash
cd mobile
flutter pub get
```

## Making Changes

### Code Style

**Python (Backend)**
- PEP 8 style guide
- Use Black for formatting: `black backend/app`
- Type hints required: `def function(param: str) -> dict:`
- Max line length: 100 characters

**Dart (Mobile)**
- Follow Dart style guide
- Use `dart format` for formatting
- Null safety required
- Document public APIs

### Commit Messages
Use clear, descriptive commit messages:
```
feat: Add voice input for Punjabi language
fix: Resolve issue with PDF export on iOS
docs: Update API documentation for analysis endpoint
test: Add tests for LLM service
```

### Branch Naming
- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation updates
- `test/` - Test additions
- `refactor/` - Code refactoring

## Pull Request Process

1. **Update** your branch with latest main:
   ```bash
   git fetch origin
   git rebase origin/main
   ```

2. **Write** or update tests:
   - Backend: `backend/tests/`
   - Mobile: `mobile/test/`

3. **Run** tests locally:
   ```bash
   # Backend
   pytest backend/tests -v
   
   # Mobile
   flutter test
   ```

4. **Format** your code:
   ```bash
   # Backend
   black backend/app
   
   # Mobile
   dart format lib/ test/
   ```

5. **Push** to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Open** a Pull Request with:
   - Clear title and description
   - Reference any related issues (#123)
   - Screenshots for UI changes
   - Test results

## Areas for Contribution

### Backend
- [ ] Add more LLM providers (Llama, locally hosted)
- [ ] Implement caching layer
- [ ] Add batch processing for documents
- [ ] Expand legal corpus with more acts/sections
- [ ] Add multi-language support beyond Hindi/Punjabi

### Mobile
- [ ] Improve UI/UX
- [ ] Add offline capabilities
- [ ] Implement push notifications
- [ ] Add document sharing features
- [ ] Improve accessibility for visually impaired

### Documentation
- [ ] Translate documentation to Hindi/Punjabi
- [ ] Add more examples and use cases
- [ ] Create video tutorials
- [ ] Add FAQ section
- [ ] Document deployment procedures

### Legal Corpus
- [ ] Add more states' specific laws
- [ ] Include landmark court judgments
- [ ] Add precedent cases
- [ ] Expand template library
- [ ] Add more dispute types

### Testing
- [ ] Increase test coverage
- [ ] Add integration tests
- [ ] Add performance tests
- [ ] Add security tests
- [ ] Create test fixtures

### DevOps
- [ ] Improve CI/CD pipelines
- [ ] Add monitoring/logging
- [ ] Create deployment automation
- [ ] Add security scanning
- [ ] Improve documentation

## Testing Guidelines

### Backend Tests
```python
import pytest
from app.services.llm_service import LLMService

@pytest.mark.asyncio
async def test_analyze_dispute():
    """Test dispute analysis"""
    service = LLMService()
    result = await service.analyze_dispute(
        description="My landlord...",
        language="hi",
        state="Delhi"
    )
    assert result["case_type"] is not None
    assert len(result["applicable_laws"]) > 0
```

### Mobile Tests
```dart
void main() {
  group('ApiService', () {
    test('transcribeAudio returns transcribed text', () async {
      final service = ApiService();
      final result = await service.transcribeAudio(
        filePath: 'test_audio.mp3',
        language: 'hi',
      );
      expect(result['status'], 'success');
      expect(result['text'], isNotNull);
    });
  });
}
```

## Documentation Guidelines

- Write clear, beginner-friendly documentation
- Include examples and code snippets
- Add diagrams for complex concepts
- Keep README.md up to date
- Document breaking changes

## Reporting Bugs

1. **Check** existing issues to avoid duplicates
2. **Create** a new issue with:
   - Clear title
   - Detailed description
   - Steps to reproduce
   - Expected vs actual behavior
   - System information (OS, Python version, etc.)
   - Screenshots/logs if applicable

## Feature Requests

1. **Discuss** ideas in discussions/issues first
2. **Create** issue with:
   - Clear title and description
   - Use cases and benefits
   - Potential challenges
   - Proposed implementation

## Review Process

- Maintainers review within 48 hours
- Code review focuses on:
  - Correctness and performance
  - Code style and documentation
  - Test coverage
  - Security implications
- Constructive feedback provided
- Approval required before merge

## Merging

- Squash commits before merge
- Use descriptive commit message
- Delete branch after merge
- Close related issues

## License

By contributing, you agree that your contributions will be licensed under the GPL-3.0 License.

## Questions?

- Open an issue with the question tag
- Join our Discord community
- Email: contribute@nyaymitra.com

## Recognition

Contributors are recognized in:
- README.md contributors section
- Release notes
- Annual report
- Website acknowledgments

Thank you for making NyayMitra better for everyone! 🙏
