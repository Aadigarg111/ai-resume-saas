# AI Resume SaaS Platform

A modern AI-powered SaaS platform that generates professional resumes by analyzing user profiles, GitHub repositories, LinkedIn profiles, and project links using Google's Gemini AI.

## Features

- **User Authentication**: Secure login/register system with JWT tokens
- **Profile Management**: Create and manage detailed user profiles
- **AI-Powered Analysis**: Analyzes GitHub, LinkedIn, and project links using Gemini AI
- **Resume Generation**: Creates professional, ATS-friendly resumes
- **Expertise Reports**: Provides detailed technology expertise analysis
- **Modern UI**: Beautiful, responsive interface built with React and Tailwind CSS
- **MongoDB Storage**: Secure data storage with MongoDB Atlas

## Tech Stack

### Backend
- **Flask**: Python web framework
- **MongoDB**: Database with PyMongo
- **Google Gemini AI**: For profile analysis and resume generation
- **JWT**: Authentication tokens
- **Flask-CORS**: Cross-origin resource sharing

### Frontend
- **React**: Frontend framework
- **Tailwind CSS**: Styling
- **Shadcn/ui**: UI components
- **Lucide Icons**: Icon library
- **Axios**: HTTP client

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 16+
- MongoDB Atlas account (or local MongoDB)
- Google Gemini API key

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment variables are already configured in `.env`**:
   ```
   MONGODB_URI=mongodb+srv://aadileetcode:3PyPy3AbgYSbTtrZ@cluster0.ppfyozj.mongodb.net/
   GEMINI_API_KEY=AIzaSyDmlVE0m_eesKqQexv0K7T2OKG9PEn8KeU
   JWT_SECRET_KEY=your-super-secret-jwt-key-change-in-production
   FLASK_ENV=development
   FLASK_DEBUG=True
   ```

5. **Run the backend**:
   ```bash
   python run.py
   ```
   
   The backend will start on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start the development server**:
   ```bash
   npm start
   ```
   
   The frontend will start on `http://localhost:3000`

## API Endpoints

### Authentication
- `POST /api/users/register` - Register new user
- `POST /api/users/login` - User login
- `GET /api/users/me` - Get current user info

### Profile Management
- `GET /api/profile` - Get user profile
- `POST /api/profile` - Create/update profile
- `POST /api/profile/skills` - Add skill
- `POST /api/profile/experience` - Add experience
- `POST /api/profile/education` - Add education

### Resume Generation
- `GET /api/resume` - Get user resumes
- `POST /api/resume/generate` - Generate new resume
- `GET /api/resume/:id` - Get specific resume
- `GET /api/resume/:id/download` - Download resume as PDF
- `GET /api/resume/:id/expertise` - Get expertise report

### Sample Data
- `GET /api/sample-resume` - Get sample resume data

## Usage

1. **Register/Login**: Create an account or login with existing credentials
2. **Create Profile**: Fill in your personal information, skills, experience, and education
3. **Add Links**: Include your GitHub, LinkedIn, and project repository links
4. **Generate Resume**: Click "Generate Resume" to create an AI-powered resume
5. **View & Download**: View your generated resume and download as PDF
6. **Expertise Report**: Get detailed analysis of your technical expertise

## Project Structure

```
├── backend/
│   ├── src/
│   │   ├── database/
│   │   │   └── config.py
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── profile.py
│   │   │   └── resume.py
│   │   ├── routes/
│   │   │   ├── user.py
│   │   │   ├── profile.py
│   │   │   ├── resume.py
│   │   │   └── sample_resume.py
│   │   ├── services/
│   │   │   └── ai_service.py
│   │   └── main.py
│   ├── .env
│   ├── requirements.txt
│   └── run.py
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ui/
│   │   │   ├── Login.jsx
│   │   │   ├── Register.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── ProfileForm.jsx
│   │   │   ├── ResumeViewer.jsx
│   │   │   ├── LandingPage.jsx
│   │   │   └── PrivateRoute.jsx
│   │   ├── contexts/
│   │   │   └── AuthContext.jsx
│   │   └── App.jsx
│   └── package.json
└── README.md
```

## Features in Detail

### AI-Powered Resume Generation
- Analyzes GitHub repositories for technical skills and projects
- Extracts professional information from LinkedIn profiles
- Reviews project links to understand technology stack
- Generates tailored resume content using Gemini AI
- Creates expertise reports with skill level assessments

### Authentication & Security
- JWT-based authentication
- Password hashing with Werkzeug
- Protected API routes
- Secure session management

### Modern UI/UX
- Responsive design for all devices
- Dark mode support
- Beautiful animations and transitions
- Intuitive user interface
- Loading states and error handling

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support or questions, please open an issue in the GitHub repository.

