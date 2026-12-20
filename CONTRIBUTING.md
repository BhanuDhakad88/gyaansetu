# Contributing to GyaanSetu



First of all, thank you for your interest in contributing to GyaanSetu!



GyaanSetu is an open-source, AI-powered learning assistant designed to make education more accessible through voice interaction, simple explanations, visual learning and quizzes.



We welcome contributions from developers, students, designers, educators and open-source enthusiasts.



## Ways to Contribute



You can contribute in several ways:



- Improve the frontend and user experience.

- Improve backend functionality and API performance.

- Enhance AI-generated educational explanations.

- Improve Hindi voice input and text-to-speech.

- Develop interactive visual learning experiences.

- Improve quizzes and educational content.

- Fix bugs and report issues.

- Improve documentation and testing.



## Getting Started



### 1. Fork the Repository



Fork the GyaanSetu repository to your GitHub account.



### 2. Clone Your Fork



```bash

git clone https://github.com/YOUR\_USERNAME/gyaansetu.git

cd gyaansetu

```



### 3. Create a New Branch



```bash

git checkout -b feature/your-feature-name

```



Use meaningful branch names, such as:



- feature/improve-voice-input

- fix/quiz-display

- docs/update-readme



### 4. Set Up the Project



Make sure Docker Desktop is installed and running.



Create a `.env` file in the project root and configure your own API key:



```env

GROQ\_API\_KEY=your\_api\_key\_here

```



Never commit your `.env` file or expose API keys.



Build and start the application:



```bash

docker compose up --build -d

```



Access the application:



- Frontend: http://localhost:3000

- Backend: http://localhost:8000

- API Documentation: http://localhost:8000/docs



### 5. Make Your Changes



- Follow the existing project structure.

- Write clean and readable code.

- Keep changes focused on one feature or bug.

- Avoid unnecessary dependencies.

- Do not commit API keys, passwords or other secrets.



### 6. Test Your Changes



Before submitting your contribution:



- Check that the application starts successfully.

- Test the functionality you changed.

- Check for errors in the browser console.

- Verify that existing features continue to work.



### 7. Commit Your Changes



```bash

git add .

git commit -m "Describe your changes"

```



### 8. Push Your Branch



```bash

git push origin feature/your-feature-name

```



Replace the branch name with your actual branch name.



### 9. Create a Pull Request



Open your fork on GitHub and create a Pull Request against the main branch of the original GyaanSetu repository.



In your Pull Request, explain:



- What you changed.

- Why the change is needed.

- How you tested it.

- Screenshots, if applicable.



## Reporting Bugs



If you find a bug:



1. Check whether the issue has already been reported.

2. Open a new GitHub issue.

3. Provide a clear description.

4. Include steps to reproduce the problem.

5. Attach screenshots or error messages when possible.



## Suggesting Features



We welcome ideas that improve accessibility, learning experiences, voice interaction and educational technology.



Open a feature request on GitHub and explain the problem your proposed feature solves.



## Code of Conduct



All contributors are expected to communicate respectfully and maintain a welcoming environment.



Be constructive, inclusive and professional.



## Questions and Discussions



If you have questions or want to discuss an idea, use GitHub Issues or GitHub Discussions.



## License



By contributing to GyaanSetu, you agree that your contributions will be licensed under the MIT License.



Thank you for helping make learning more accessible!



Happy Contributing!



GyaanSetu Open Source Community

