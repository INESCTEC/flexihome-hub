# Contributing to HEMS Hub

Thank you for your interest in contributing to **HEMS Hub** 🎉  
We welcome all contributions, whether they are bug fixes, new features, documentation improvements, or ideas for enhancements.

---

## 🛠 How to Contribute

1. **Fork the repository**
   - Click the "Fork" button at the top right of the repo page.

2. **Clone your fork locally**
   ```bash
   git clone https://gitlab.inesctec.pt/cpes/european-projects/hedge-iot/hems/hems-hub
   cd hems-hub
   ```

3. **Create a new branch**
   ```bash
   git checkout -b feature/my-new-feature
   ```

4. **Make your changes**
   - Keep code clean and follow existing project structure.
   - Add or update tests if applicable.

5. **Run tests before committing**
   ```bash
   pytest
   ```

6. **Commit your changes**
   ```bash
   git commit -m "Add my new feature"
   ```

7. **Push your branch**
   ```bash
   git push origin feature/my-new-feature
   ```

8. **Open a Pull Request**
   - Go to the original repo and open a PR from your fork/branch.

---

## 📋 Guidelines

- Follow [PEP8](https://peps.python.org/pep-0008/) coding standards.
- Use clear commit messages (e.g., `Fix MQTT reconnect issue`).
- Keep pull requests focused – avoid mixing unrelated changes.
- Update documentation (`README.md`) if you add a new feature.
- Ensure all tests pass before requesting a review.

---

## 🧪 Running Tests

Lint code with:
```bash
flake8 core/ devices/ mqtt/
```

---

If you encounter issues, feel free to:
- Open an [Issue](../../issues)
- Suggest improvements
- Submit pull requests

