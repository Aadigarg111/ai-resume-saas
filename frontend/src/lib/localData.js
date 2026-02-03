const PROFILE_KEY = 'resumeai_profile';
const RESUMES_KEY = 'resumeai_resumes';

const safeJsonParse = (value, fallback) => {
  try {
    return value ? JSON.parse(value) : fallback;
  } catch (error) {
    return fallback;
  }
};

export const getProfile = () => {
  if (typeof window === 'undefined') {
    return null;
  }
  return safeJsonParse(window.localStorage.getItem(PROFILE_KEY), null);
};

export const saveProfile = (profile) => {
  if (typeof window === 'undefined') {
    return null;
  }
  const payload = {
    ...profile,
    updated_at: new Date().toISOString()
  };
  window.localStorage.setItem(PROFILE_KEY, JSON.stringify(payload));
  return payload;
};

export const getResumes = () => {
  if (typeof window === 'undefined') {
    return [];
  }
  return safeJsonParse(window.localStorage.getItem(RESUMES_KEY), []);
};

const buildResumeContent = (profile) => {
  const experienceList = profile.experience
    ?.map((exp) => `
      <li>
        <strong>${exp.position || 'Role'} - ${exp.company || 'Company'}</strong>
        <div>${exp.duration || 'Duration'} </div>
        <p>${exp.description || ''}</p>
      </li>
    `)
    .join('') || '';

  const educationList = profile.education
    ?.map((edu) => `
      <li>
        <strong>${edu.degree || 'Degree'}</strong> - ${edu.institution || 'Institution'}
        <div>${edu.year || 'Year'} ${edu.gpa ? `• GPA ${edu.gpa}` : ''}</div>
      </li>
    `)
    .join('') || '';

  const skillsList = profile.skills
    ?.map((skill) => `<li>${skill}</li>`)
    .join('') || '';

  return `
    <section>
      <h2>Professional Summary</h2>
      <p>
        Experienced professional with a focus on ${
          profile.skills?.slice(0, 3).join(', ') || 'modern tools'
        }. Passionate about building impactful products and collaborating across teams.
      </p>
    </section>
    <section>
      <h2>Skills</h2>
      <ul>${skillsList}</ul>
    </section>
    <section>
      <h2>Work Experience</h2>
      <ul>${experienceList}</ul>
    </section>
    <section>
      <h2>Education</h2>
      <ul>${educationList}</ul>
    </section>
  `;
};

const buildExpertiseReport = (profile) => {
  const skills = profile.skills || [];
  const skillScores = skills.map((skill, index) => {
    const score = Math.min(95, 60 + index * 7);
    return {
      name: skill,
      score,
      description: `Demonstrated strength in ${skill} through project and experience history.`
    };
  });

  const overallScore = skills.length
    ? Math.min(96, 70 + skills.length * 3)
    : 68;

  return {
    overall_score: overallScore,
    skills: skillScores,
    strengths: [
      'Strong commitment to continuous learning',
      'Ability to translate requirements into deliverables',
      'Balanced technical and collaborative skills'
    ],
    recommendations: [
      'Expand project portfolio with measurable outcomes',
      'Highlight leadership and mentoring experiences',
      'Keep skills section aligned with target roles'
    ],
    summary:
      'This resume reflects a solid foundation with clear opportunities to emphasize impact and outcomes.'
  };
};

export const generateResume = (profile) => {
  if (typeof window === 'undefined') {
    return null;
  }
  const resumes = getResumes();
  const id =
    (typeof crypto !== 'undefined' && crypto.randomUUID?.()) ||
    `${Date.now()}-${Math.random().toString(16).slice(2)}`;

  const resume = {
    id,
    created_at: new Date().toISOString(),
    content: buildResumeContent(profile),
    pdf_path: 'local',
    expertise_report: buildExpertiseReport(profile)
  };

  const updatedResumes = [resume, ...resumes];
  window.localStorage.setItem(RESUMES_KEY, JSON.stringify(updatedResumes));
  return resume;
};

export const getResumeById = (id) => {
  const resumes = getResumes();
  return resumes.find((resume) => resume.id === id) || null;
};
