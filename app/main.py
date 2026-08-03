from fastapi import FastAPI

from app.api.routes.auth import router as auth_router
from app.api.routes.users import router as users_router
from app.api.routes.teams import router as teams_router
from app.api.routes.questions import router as questions_router
from app.api.routes.contests import router as contests_router
from app.api.routes.contest_questions import router as contest_questions_router
from app.api.routes.submissions import router as submissions_router
from app.api.routes.options import router as options_router
from app.api.routes.leaderboard import router as leaderboard_router
from app.api.routes.judge_scores import router as judge_scores_router




app = FastAPI(title="Quiz Contest System")


@app.get("/")
def root():
    return {"message": "Quiz Contest API is running"}


app.include_router(auth_router)
app.include_router(users_router)
app.include_router(teams_router)
app.include_router(questions_router)
app.include_router(contests_router)
app.include_router(contest_questions_router)
app.include_router(submissions_router)
app.include_router(options_router)
app.include_router(leaderboard_router)
app.include_router(judge_scores_router)