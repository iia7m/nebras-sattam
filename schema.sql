CREATE EXTENSION IF NOT EXISTS vector;

CREATE TYPE college_enum AS ENUM ('engineering', 'cs', 'medicine', 'business');

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    university_id VARCHAR(20) UNIQUE NOT NULL,
    name_ar VARCHAR(100) NOT NULL,
    name_en VARCHAR(100),
    college college_enum NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TYPE cognitive_style_enum AS ENUM ('visual', 'analytical', 'problem_solver', 'memorizer');
CREATE TYPE bloom_level_enum AS ENUM ('L1', 'L2', 'L3', 'L4', 'L5', 'L6');

CREATE TABLE student_profiles (
    user_id UUID PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    learning_velocity FLOAT CHECK (learning_velocity >= 0 AND learning_velocity <= 1) DEFAULT 0.5,
    cognitive_style cognitive_style_enum,
    preferred_difficulty bloom_level_enum DEFAULT 'L3',
    total_sessions INT DEFAULT 0,
    avg_session_score FLOAT DEFAULT 0.0,
    last_active TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TABLE courses (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    course_code VARCHAR(10) UNIQUE NOT NULL,
    name_ar VARCHAR(150),
    name_en VARCHAR(150),
    college college_enum,
    credit_hours INT,
    instructor_name VARCHAR(100),
    instructor_dna JSONB
);

CREATE TABLE knowledge_chunks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    course_id UUID REFERENCES courses(id),
    chunk_text TEXT NOT NULL,
    chunk_embedding VECTOR(768),
    chapter_title VARCHAR(200),
    topic_tags JSONB,
    source_file VARCHAR(200),
    page_number INT
);
CREATE INDEX ON knowledge_chunks USING hnsw (chunk_embedding vector_cosine_ops);

CREATE TYPE gap_severity_enum AS ENUM ('critical', 'moderate', 'low');

CREATE TABLE knowledge_gap_analysis (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    course_id UUID REFERENCES courses(id),
    topic_tag VARCHAR(100) NOT NULL,
    mastery_score FLOAT CHECK (mastery_score >= 0 AND mastery_score <= 1),
    attempt_count INT DEFAULT 1,
    last_assessed_at TIMESTAMP WITH TIME ZONE,
    gap_severity gap_severity_enum,
    UNIQUE(user_id, course_id, topic_tag)
);

CREATE TABLE exam_sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    course_id UUID REFERENCES courses(id),
    questions JSONB NOT NULL,
    student_answers JSONB,
    bloom_levels_tested INT[],
    score_percentage FLOAT,
    ai_feedback TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TABLE youtube_resource_map (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    topic_tag VARCHAR(100) NOT NULL,
    video_id VARCHAR(50) NOT NULL,
    channel_name VARCHAR(100),
    relevance_score FLOAT,
    approved BOOLEAN DEFAULT FALSE,
    mapped_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

ALTER TABLE student_profiles ENABLE ROW LEVEL SECURITY;
ALTER TABLE knowledge_gap_analysis ENABLE ROW LEVEL SECURITY;
ALTER TABLE exam_sessions ENABLE ROW LEVEL SECURITY;

CREATE POLICY user_access_profiles ON student_profiles FOR ALL USING (user_id = current_setting('app.current_user_id')::UUID);
CREATE POLICY user_access_gaps ON knowledge_gap_analysis FOR ALL USING (user_id = current_setting('app.current_user_id')::UUID);
CREATE POLICY user_access_exams ON exam_sessions FOR ALL USING (user_id = current_setting('app.current_user_id')::UUID);
