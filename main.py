from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from schemas import TeamCreate, TeamUpdate, TeamResponse
from services import (
    get_all_teams,
    get_team_by_id,
    create_team,
    update_team,
    delete_team,
    search_team_by_group,
    sort_teams_by_points
)

Base.metadata.create_all(bind=engine)

app = FastAPI()

# API kiểm tra server
@app.get("/")
def home():
    return {"message": "World Cup API is running!"}


# API lấy danh sách đội tuyển
@app.get("/teams", response_model=list[TeamResponse])
def get_teams(db: Session = Depends(get_db)):
    return get_all_teams(db)


# API lấy chi tiết đội tuyển
@app.get("/teams/{team_id}", response_model=TeamResponse)
def get_team(team_id: int, db: Session = Depends(get_db)):
    team = get_team_by_id(db, team_id)

    if team is None:
        raise HTTPException(
            status_code=404,
            detail="Team not found"
        )

    return team

# API thêm đội tuyển
@app.post("/teams", response_model=TeamResponse)
def add_team(team: TeamCreate, db: Session = Depends(get_db)):
    return create_team(db, team)

# API cập nhật đội tuyển
@app.put("/teams/{team_id}", response_model=TeamResponse)
def edit_team(team_id: int, team: TeamUpdate, db: Session = Depends(get_db)):
    updated_team = update_team(db, team_id, team)

    if updated_team is None:
        raise HTTPException(
            status_code=404,
            detail="Team not found"
        )

    return updated_team

# API xóa đội tuyển
@app.delete("/teams/{team_id}")
def remove_team(team_id: int, db: Session = Depends(get_db)):
    deleted_team = delete_team(db, team_id)

    if deleted_team is None:
        raise HTTPException(
            status_code=404,
            detail="Team not found"
        )

    return {"message": "Delete successfully"}

# API tìm kiếm theo bảng đấu
@app.get("/teams/search", response_model=list[TeamResponse])
def search_team(group_name: str, db: Session = Depends(get_db)):
    return search_team_by_group(db, group_name)

# API sắp xếp theo điểm
@app.get("/teams/sort", response_model=list[TeamResponse])
def sort_team(order: str = "desc", db: Session = Depends(get_db)):
    return sort_teams_by_points(db, order)