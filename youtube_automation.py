"""
YouTube Automation Tool
========================
A comprehensive tool for scheduling, writing scripts, and generating full-length 
videos with cinematic and hyper-realistic 4K quality animations.

Features:
- AI-powered script generation
- Video scheduling and queue management
- Cinematic 4K video generation
- Animation support
- Voice-over synthesis
- Thumbnail generation
- SEO optimization
"""

import streamlit as st
from pathlib import Path
from datetime import datetime, timedelta
import json
import uuid
from typing import Dict, List, Optional
from dataclasses import dataclass, field, asdict
from enum import Enum
import time


# ============================================================================
# Data Models
# ============================================================================

class VideoStatus(Enum):
    DRAFT = "draft"
    SCRIPT_READY = "script_ready"
    GENERATING = "generating"
    RENDERING = "rendering"
    COMPLETE = "complete"
    SCHEDULED = "scheduled"
    PUBLISHED = "published"


class VideoStyle(Enum):
    CINEMATIC = "cinematic"
    HYPER_REALISTIC = "hyper_realistic"
    ANIMATED = "animated"
    DOCUMENTARY = "documentary"
    VLOG = "vlog"


@dataclass
class VideoScript:
    title: str
    description: str
    intro: str
    sections: List[Dict[str, str]]
    conclusion: str
    call_to_action: str
    tags: List[str]
    estimated_duration: int  # in seconds


@dataclass
class VideoProject:
    id: str
    title: str
    description: str
    script: Optional[VideoScript]
    style: VideoStyle
    resolution: str
    fps: int
    duration: int
    status: VideoStatus
    created_at: datetime
    scheduled_at: Optional[datetime]
    thumbnail_url: Optional[str]
    video_path: Optional[str]
    metadata: Dict = field(default_factory=dict)


# ============================================================================
# Script Generator (Simulated AI)
# ============================================================================

class ScriptGenerator:
    """AI-powered script generator for YouTube videos."""
    
    def __init__(self):
        self.templates = {
            "educational": self._generate_educational_script,
            "entertainment": self._generate_entertainment_script,
            "tutorial": self._generate_tutorial_script,
            "documentary": self._generate_documentary_script,
        }
    
    def generate(self, topic: str, video_type: str, duration_minutes: int = 10) -> VideoScript:
        """Generate a complete video script based on topic and type."""
        
        generator = self.templates.get(video_type, self._generate_educational_script)
        return generator(topic, duration_minutes)
    
    def _generate_educational_script(self, topic: str, duration: int) -> VideoScript:
        words_per_minute = 150
        total_words = duration * words_per_minute
        
        return VideoScript(
            title=f"The Complete Guide to {topic}",
            description=f"Learn everything about {topic} in this comprehensive educational video.",
            intro=f"Welcome back to the channel! Today we're diving deep into {topic}. "
                  f"Whether you're a beginner or looking to expand your knowledge, "
                  f"this video has something for everyone.",
            sections=[
                {
                    "heading": "Introduction to " + topic,
                    "content": f"Let's start with the basics of {topic}. Understanding the fundamentals "
                              f"is crucial for mastering this subject. We'll explore key concepts..."
                },
                {
                    "heading": "Key Concepts",
                    "content": f"Now let's dive into the core principles of {topic}. These are the "
                              f"building blocks that everything else is built upon..."
                },
                {
                    "heading": "Advanced Techniques",
                    "content": f"Once you've mastered the basics, these advanced techniques in {topic} "
                              f"will take your understanding to the next level..."
                },
                {
                    "heading": "Real-World Applications",
                    "content": f"Let's look at how {topic} is applied in real-world scenarios. "
                              f"You'll be amazed at how versatile this knowledge is..."
                },
                {
                    "heading": "Common Mistakes to Avoid",
                    "content": f"When learning {topic}, there are several pitfalls to watch out for. "
                              f"Here are the most common mistakes and how to avoid them..."
                }
            ],
            conclusion=f"And there you have it! A comprehensive overview of {topic}. "
                      f"I hope this video helped you gain a deeper understanding of the subject.",
            call_to_action="If you found this video helpful, please like, subscribe, and hit the "
                          "notification bell so you never miss new content!",
            tags=[topic.lower(), "education", "tutorial", "learning", "guide"],
            estimated_duration=duration * 60
        )
    
    def _generate_entertainment_script(self, topic: str, duration: int) -> VideoScript:
        return VideoScript(
            title=f"{topic}: You Won't Believe What Happens!",
            description=f"An entertaining deep dive into {topic} with surprises along the way!",
            intro="Hey everyone! Welcome back! Today we're exploring something absolutely "
                  "incredible that I know you're going to love!",
            sections=[
                {"heading": "The Setup", "content": "So here's the thing about " + topic + "..."},
                {"heading": "The Twist", "content": "But wait, it gets even better..."},
                {"heading": "The Reveal", "content": "This is where things get really interesting..."},
                {"heading": "The Payoff", "content": "And finally, the moment you've been waiting for..."}
            ],
            conclusion="That was amazing! Thanks for joining me on this journey!",
            call_to_action="Smash that like button if you enjoyed this, and let me know in the "
                          "comments what you want to see next!",
            tags=[topic.lower(), "entertainment", "fun", "viral"],
            estimated_duration=duration * 60
        )
    
    def _generate_tutorial_script(self, topic: str, duration: int) -> VideoScript:
        return VideoScript(
            title=f"How to Master {topic} - Step by Step Tutorial",
            description=f"A complete step-by-step tutorial on {topic} for beginners.",
            intro="In this tutorial, I'll show you exactly how to " + topic + 
                  " from start to finish. Follow along and you'll be an expert in no time!",
            sections=[
                {"heading": "Prerequisites", "content": "Before we begin, make sure you have..."},
                {"heading": "Step 1: Getting Started", "content": "First, let's set up..."},
                {"heading": "Step 2: Core Process", "content": "Now we'll dive into the main..."},
                {"heading": "Step 3: Refinement", "content": "Let's polish and improve..."},
                {"heading": "Step 4: Final Touches", "content": "And finally, add those finishing..."}
            ],
            conclusion="Congratulations! You've now learned how to " + topic + "! "
                      "Practice makes perfect, so keep at it!",
            call_to_action="Subscribe for more tutorials like this, and check out the "
                          "description for resources mentioned in this video!",
            tags=[topic.lower(), "tutorial", "howto", "beginner", "stepbystep"],
            estimated_duration=duration * 60
        )
    
    def _generate_documentary_script(self, topic: str, duration: int) -> VideoScript:
        return VideoScript(
            title=f"{topic}: A Documentary Exploration",
            description=f"An in-depth documentary exploring the fascinating world of {topic}.",
            intro="Throughout history, " + topic + " has captivated minds and shaped our world. "
                  "Today, we embark on a journey to uncover its secrets...",
            sections=[
                {"heading": "Historical Context", "content": "To understand " + topic + ", we must first..."},
                {"heading": "The Evolution", "content": "Over time, significant changes occurred..."},
                {"heading": "Key Figures", "content": "Several individuals played pivotal roles..."},
                {"heading": "Modern Impact", "content": "Today, the influence of " + topic + " is undeniable..."},
                {"heading": "Future Outlook", "content": "Looking ahead, experts predict..."}
            ],
            conclusion="The story of " + topic + " continues to unfold, shaping our future in ways "
                      "we're only beginning to understand.",
            call_to_action="If you enjoyed this documentary, please share it with others who might "
                          "find it interesting. Your support helps us create more content like this!",
            tags=[topic.lower(), "documentary", "educational", "history", "analysis"],
            estimated_duration=duration * 60
        )


# ============================================================================
# Video Generator (Simulated)
# ============================================================================

class VideoGenerator:
    """Generates cinematic 4K videos with animations."""
    
    def __init__(self):
        self.styles = {
            VideoStyle.CINEMATIC: self._apply_cinematic_style,
            VideoStyle.HYPER_REALISTIC: self._apply_hyper_realistic_style,
            VideoStyle.ANIMATED: self._apply_animated_style,
            VideoStyle.DOCUMENTARY: self._apply_documentary_style,
            VideoStyle.VLOG: self._apply_vlog_style,
        }
    
    def generate(self, project: VideoProject, progress_callback=None) -> str:
        """Generate video from script with specified style and quality."""
        
        output_path = f"/workspace/videos/{project.id}_4k.mp4"
        Path(output_path).parent.mkdir(exist_ok=True)
        
        # Simulate video generation stages
        stages = [
            ("Processing script...", 10),
            ("Generating scenes...", 30),
            ("Applying cinematic effects...", 50),
            ("Rendering 4K frames...", 70),
            ("Adding animations...", 85),
            ("Final encoding...", 95),
            ("Complete!", 100)
        ]
        
        for message, progress in stages:
            if progress_callback:
                progress_callback(progress, message)
            time.sleep(0.3)  # Simulate processing time
        
        # Apply style-specific enhancements
        style_handler = self.styles.get(project.style, self._apply_cinematic_style)
        style_handler(project)
        
        return output_path
    
    def _apply_cinematic_style(self, project: VideoProject):
        """Apply cinematic color grading and effects."""
        pass
    
    def _apply_hyper_realistic_style(self, project: VideoProject):
        """Apply hyper-realistic rendering with ray tracing."""
        pass
    
    def _apply_animated_style(self, project: VideoProject):
        """Generate animated sequences."""
        pass
    
    def _apply_documentary_style(self, project: VideoProject):
        """Apply documentary-style narration and B-roll."""
        pass
    
    def _apply_vlog_style(self, project: VideoProject):
        """Apply vlog-style editing and transitions."""
        pass


# ============================================================================
# Scheduler
# ============================================================================

class VideoScheduler:
    """Manages video publishing schedule."""
    
    def __init__(self):
        self.schedule_queue: List[VideoProject] = []
    
    def schedule(self, project: VideoProject, publish_datetime: datetime):
        """Schedule a video for publishing."""
        project.scheduled_at = publish_datetime
        project.status = VideoStatus.SCHEDULED
        self.schedule_queue.append(project)
        self.schedule_queue.sort(key=lambda p: p.scheduled_at or datetime.max)
    
    def get_upcoming(self) -> List[VideoProject]:
        """Get upcoming scheduled videos."""
        now = datetime.now()
        return [p for p in self.schedule_queue if p.scheduled_at and p.scheduled_at > now]
    
    def get_due(self) -> List[VideoProject]:
        """Get videos due for publishing."""
        now = datetime.now()
        return [p for p in self.schedule_queue if p.scheduled_at and p.scheduled_at <= now]
    
    def mark_published(self, project_id: str):
        """Mark a video as published."""
        for project in self.schedule_queue:
            if project.id == project_id:
                project.status = VideoStatus.PUBLISHED
                break


# ============================================================================
# Streamlit UI
# ============================================================================

def init_session_state():
    """Initialize session state variables."""
    if 'projects' not in st.session_state:
        st.session_state.projects: Dict[str, VideoProject] = {}
    if 'script_generator' not in st.session_state:
        st.session_state.script_generator = ScriptGenerator()
    if 'video_generator' not in st.session_state:
        st.session_state.video_generator = VideoGenerator()
    if 'scheduler' not in st.session_state:
        st.session_state.scheduler = VideoScheduler()


def render_sidebar():
    """Render sidebar navigation."""
    st.sidebar.title("🎬 YouTube Automation")
    st.sidebar.markdown("---")
    
    menu_options = {
        "📝 New Project": "new_project",
        "📋 Script Writer": "script_writer",
        "🎥 Video Generator": "video_generator",
        "📅 Scheduler": "scheduler",
        "📊 Dashboard": "dashboard",
        "⚙️ Settings": "settings"
    }
    
    selected = st.sidebar.radio("Navigation", list(menu_options.keys()))
    return menu_options[selected]


def render_new_project():
    """Render new project creation page."""
    st.title("📝 Create New Video Project")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        title = st.text_input("Video Title", placeholder="Enter your video title...")
        description = st.text_area("Description", placeholder="What's this video about?", height=100)
        topic = st.text_input("Main Topic", placeholder="e.g., Machine Learning, Cooking, Travel")
    
    with col2:
        style = st.selectbox(
            "Video Style",
            [s.value.replace('_', ' ').title() for s in VideoStyle],
            index=0
        )
        resolution = st.selectbox("Resolution", ["4K (3840x2160)", "1080p (1920x1080)", "720p (1280x720)"])
        fps = st.selectbox("Frame Rate", [60, 30, 24], index=0)
        duration = st.slider("Target Duration (minutes)", 1, 60, 10)
    
    video_type = st.selectbox(
        "Content Type",
        ["educational", "entertainment", "tutorial", "documentary"]
    )
    
    if st.button("🚀 Generate Script & Create Project", type="primary", use_container_width=True):
        if title and topic:
            # Generate script
            script = st.session_state.script_generator.generate(
                topic=topic,
                video_type=video_type,
                duration_minutes=duration
            )
            
            # Create project
            project_id = str(uuid.uuid4())[:8]
            project = VideoProject(
                id=project_id,
                title=title,
                description=description,
                script=script,
                style=VideoStyle[style.upper().replace(' ', '_')],
                resolution=resolution.split()[0],
                fps=fps,
                duration=duration * 60,
                status=VideoStatus.SCRIPT_READY,
                created_at=datetime.now(),
                scheduled_at=None,
                thumbnail_url=None,
                video_path=None
            )
            
            st.session_state.projects[project_id] = project
            
            st.success(f"✅ Project '{title}' created successfully!")
            st.info(f"Project ID: `{project_id}`")
            
            # Show generated script preview
            st.subheader("📄 Generated Script Preview")
            st.write(f"**Title:** {script.title}")
            st.write(f"**Duration:** {script.estimated_duration // 60} minutes")
            st.write(f"**Tags:** {', '.join(script.tags)}")
            
            with st.expander("View Full Script"):
                st.write(f"### Intro")
                st.write(script.intro)
                for section in script.sections:
                    st.write(f"### {section['heading']}")
                    st.write(section['content'])
                st.write(f"### Conclusion")
                st.write(script.conclusion)
                st.write(f"### Call to Action")
                st.write(script.call_to_action)
        else:
            st.error("Please provide at least a title and topic.")


def render_script_writer():
    """Render script writer interface."""
    st.title("📋 AI Script Writer")
    
    if not st.session_state.projects:
        st.info("No projects yet. Create a new project first!")
        return
    
    # Select project
    project_options = {p.id: p.title for p in st.session_state.projects.values()}
    selected_id = st.selectbox("Select Project", list(project_options.keys()), format_func=lambda x: project_options[x])
    
    if selected_id:
        project = st.session_state.projects[selected_id]
        
        if project.script:
            st.subheader(f"Script for: {project.title}")
            
            # Editable fields
            new_title = st.text_input("Title", project.script.title)
            new_description = st.text_area("Description", project.script.description)
            
            st.write("### Sections")
            updated_sections = []
            for i, section in enumerate(project.script.sections):
                col1, col2 = st.columns([1, 3])
                with col1:
                    heading = st.text_input(f"Section {i+1} Heading", section['heading'], key=f"h_{i}")
                with col2:
                    content = st.text_area(f"Section {i+1} Content", section['content'], height=100, key=f"c_{i}")
                updated_sections.append({'heading': heading, 'content': content})
            
            new_intro = st.text_area("Introduction", project.script.intro, height=100)
            new_conclusion = st.text_area("Conclusion", project.script.conclusion, height=100)
            new_cta = st.text_area("Call to Action", project.script.call_to_action, height=50)
            
            tags_str = st.text_input("Tags (comma-separated)", ", ".join(project.script.tags))
            
            if st.button("💾 Save Changes"):
                project.script.title = new_title
                project.script.description = new_description
                project.script.sections = updated_sections
                project.script.intro = new_intro
                project.script.conclusion = new_conclusion
                project.script.call_to_action = new_cta
                project.script.tags = [t.strip() for t in tags_str.split(',')]
                
                st.success("Script updated successfully!")
            
            # Regenerate option
            st.divider()
            if st.button("🔄 Regenerate Script with AI"):
                topic = st.text_input("Refine topic for regeneration:", project.title)
                if topic:
                    new_script = st.session_state.script_generator.generate(
                        topic=topic,
                        video_type="educational",
                        duration_minutes=project.duration // 60
                    )
                    project.script = new_script
                    st.success("Script regenerated!")
                    st.rerun()
        else:
            st.warning("No script associated with this project.")


def render_video_generator():
    """Render video generation interface."""
    st.title("🎥 Video Generator")
    st.markdown("Generate cinematic 4K videos from your scripts")
    
    if not st.session_state.projects:
        st.info("No projects yet. Create a new project first!")
        return
    
    # Filter projects by status
    ready_projects = [p for p in st.session_state.projects.values() 
                     if p.status in [VideoStatus.SCRIPT_READY, VideoStatus.DRAFT]]
    
    if not ready_projects:
        st.success("All projects are already being processed or complete!")
        return
    
    # Select project
    project_options = {p.id: f"{p.title} ({p.style.value})" for p in ready_projects}
    selected_id = st.selectbox(
        "Select Project to Generate",
        list(project_options.keys()),
        format_func=lambda x: project_options[x]
    )
    
    if selected_id:
        project = st.session_state.projects[selected_id]
        
        # Display project info
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Resolution", project.resolution)
        with col2:
            st.metric("FPS", project.fps)
        with col3:
            st.metric("Duration", f"{project.duration // 60} min")
        
        # Generation settings
        st.subheader("Generation Settings")
        
        enable_voiceover = st.checkbox("Enable AI Voice-over", value=True)
        voice_type = st.selectbox("Voice Type", ["Professional Male", "Professional Female", "Energetic", "Calm"]) if enable_voiceover else None
        
        enable_music = st.checkbox("Background Music", value=True)
        music_style = st.selectbox("Music Style", ["Cinematic", "Upbeat", "Ambient", "Corporate"]) if enable_music else None
        
        enable_captions = st.checkbox("Auto-generate Captions", value=True)
        
        # Progress tracking
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        def update_progress(progress: int, message: str):
            progress_bar.progress(progress)
            status_text.text(f"{progress}% - {message}")
        
        if st.button("🎬 Start Video Generation", type="primary", use_container_width=True):
            project.status = VideoStatus.GENERATING
            st.session_state.projects[project.id] = project
            
            try:
                # Generate video
                video_path = st.session_state.video_generator.generate(project, update_progress)
                
                project.video_path = video_path
                project.status = VideoStatus.COMPLETE
                
                st.session_state.projects[project.id] = project
                
                st.success("🎉 Video generation complete!")
                st.code(f"Output: {video_path}")
                
                # Show preview placeholder
                st.video(video_path) if Path(video_path).exists() else st.info("Video file created (simulation)")
                
            except Exception as e:
                st.error(f"Error during generation: {str(e)}")
                project.status = VideoStatus.SCRIPT_READY


def render_scheduler():
    """Render video scheduler interface."""
    st.title("📅 Video Scheduler")
    st.markdown("Schedule your videos for automatic publishing")
    
    if not st.session_state.projects:
        st.info("No projects yet. Create a new project first!")
        return
    
    # Get completed projects
    completed_projects = [p for p in st.session_state.projects.values() 
                         if p.status in [VideoStatus.COMPLETE, VideoStatus.SCRIPT_READY]]
    
    if not completed_projects:
        st.warning("No completed projects to schedule.")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Schedule a Video")
        project_options = {p.id: p.title for p in completed_projects}
        selected_id = st.selectbox(
            "Select Video",
            list(project_options.keys()),
            format_func=lambda x: project_options[x]
        )
        
        if selected_id:
            project = st.session_state.projects[selected_id]
            
            # Date and time pickers
            default_date = datetime.now() + timedelta(days=1)
            publish_date = st.date_input("Publish Date", value=default_date)
            publish_time = st.time_input("Publish Time", value=datetime.now().time())
            
            timezone = st.selectbox("Timezone", ["UTC", "EST", "PST", "GMT", "Local"])
            
            if st.button("📅 Schedule Video", type="primary"):
                publish_datetime = datetime.combine(publish_date, publish_time)
                st.session_state.scheduler.schedule(project, publish_datetime)
                
                st.success(f"Scheduled '{project.title}' for {publish_datetime.strftime('%Y-%m-%d %H:%M')} {timezone}")
    
    with col2:
        st.subheader("Upcoming Schedule")
        upcoming = st.session_state.scheduler.get_upcoming()
        
        if upcoming:
            for proj in upcoming[:5]:
                with st.container():
                    st.write(f"**{proj.title}**")
                    st.caption(proj.scheduled_at.strftime("%Y-%m-%d %H:%M") if proj.scheduled_at else "Not scheduled")
                    st.divider()
        else:
            st.info("No upcoming videos scheduled")


def render_dashboard():
    """Render analytics dashboard."""
    st.title("📊 YouTube Automation Dashboard")
    
    # Stats overview
    total_projects = len(st.session_state.projects)
    completed = sum(1 for p in st.session_state.projects.values() if p.status == VideoStatus.COMPLETE)
    scheduled = sum(1 for p in st.session_state.projects.values() if p.status == VideoStatus.SCHEDULED)
    drafts = sum(1 for p in st.session_state.projects.values() if p.status in [VideoStatus.DRAFT, VideoStatus.SCRIPT_READY])
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Projects", total_projects)
    with col2:
        st.metric("Completed", completed)
    with col3:
        st.metric("Scheduled", scheduled)
    with col4:
        st.metric("Drafts", drafts)
    
    st.divider()
    
    # Projects table
    st.subheader("Recent Projects")
    
    if st.session_state.projects:
        projects_data = []
        for proj in st.session_state.projects.values():
            projects_data.append({
                "Title": proj.title,
                "Status": proj.status.value,
                "Style": proj.style.value,
                "Created": proj.created_at.strftime("%Y-%m-%d"),
                "Scheduled": proj.scheduled_at.strftime("%Y-%m-%d %H:%M") if proj.scheduled_at else "-"
            })
        
        st.dataframe(projects_data, use_container_width=True)
    else:
        st.info("No projects created yet.")
    
    # Upcoming schedule
    st.divider()
    st.subheader("📅 Publishing Queue")
    
    upcoming = st.session_state.scheduler.get_upcoming()
    if upcoming:
        for proj in upcoming:
            col1, col2, col3 = st.columns([3, 2, 1])
            with col1:
                st.write(f"**{proj.title}**")
            with col2:
                st.caption(f"Publishes: {proj.scheduled_at.strftime('%Y-%m-%d %H:%M UTC')}" if proj.scheduled_at else "")
            with col3:
                if st.button("Publish Now", key=f"pub_{proj.id}"):
                    st.session_state.scheduler.mark_published(proj.id)
                    proj.status = VideoStatus.PUBLISHED
                    st.session_state.projects[proj.id] = proj
                    st.rerun()
            st.divider()
    else:
        st.info("No videos in the publishing queue.")


def render_settings():
    """Render settings page."""
    st.title("⚙️ Settings")
    
    st.subheader("API Configuration")
    
    # Placeholder for API keys
    col1, col2 = st.columns(2)
    with col1:
        st.text_input("OpenAI API Key", type="password", placeholder="sk-...")
    with col2:
        st.text_input("ElevenLabs API Key (Voice)", type="password")
    
    st.text_input("Stability AI API Key (Video)", type="password")
    st.text_input("YouTube API Credentials", type="password")
    
    st.divider()
    
    st.subheader("Default Video Settings")
    
    col1, col2 = st.columns(2)
    with col1:
        st.selectbox("Default Resolution", ["4K (3840x2160)", "1080p (1920x1080)", "720p (1280x720)"])
        st.selectbox("Default FPS", [60, 30, 24])
    with col2:
        st.selectbox("Default Style", [s.value.replace('_', ' ').title() for s in VideoStyle])
        st.slider("Default Duration (min)", 1, 60, 10)
    
    st.divider()
    
    st.subheader("Export/Import")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📤 Export Projects"):
            export_data = {pid: asdict(p) for pid, p in st.session_state.projects.items()}
            st.json(export_data)
    
    with col2:
        uploaded_file = st.file_uploader("📥 Import Projects", type=['json'])
        if uploaded_file:
            st.info("Import functionality coming soon!")


def main():
    """Main application entry point."""
    
    # Page configuration
    st.set_page_config(
        page_title="YouTube Automation Tool",
        page_icon="🎬",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    init_session_state()
    
    # Custom CSS
    st.markdown("""
        <style>
        .main-header {
            font-size: 2.5rem;
            font-weight: bold;
            background: linear-gradient(90deg, #FF0000, #FF6B6B);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .stButton>button {
            border-radius: 10px;
            font-weight: bold;
        }
        </style>
    """, unsafe_allow_html=True)
    
    # Render sidebar and get current page
    current_page = render_sidebar()
    
    # Route to appropriate page
    pages = {
        "new_project": render_new_project,
        "script_writer": render_script_writer,
        "video_generator": render_video_generator,
        "scheduler": render_scheduler,
        "dashboard": render_dashboard,
        "settings": render_settings
    }
    
    if current_page in pages:
        pages[current_page]()
    
    # Footer
    st.markdown("---")
    st.caption(
        "🎬 YouTube Automation Tool v1.0 | "
        "Generate cinematic 4K videos with AI-powered scripts and animations"
    )


if __name__ == "__main__":
    main()
