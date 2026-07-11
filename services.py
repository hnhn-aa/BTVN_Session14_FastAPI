from sqlalchemy.orm import Session
from sqlalchemy import asc, desc
from models import Teams
from schemas import TeamCreate, TeamUpdate

# Lấy danh sách đội tuyển
def get_all_teams(db: Session):
    return db.query(Teams).all()

# Lấy chi tiết đội tuyển
def get_team_by_id(db: Session, team_id: int):
    return db.query(Teams).filter(Teams.id == team_id).first()

# Thêm đội tuyển mới
def create_team(db: Session, team: TeamCreate):
    new_team = Teams(
        country_name = team.country_name,
        coach_name = team.coach_name,
        group_name = team.group_name,
        points = team.points
    )

    db.add(new_team)
    db.commit()
    db.refresh(new_team)

    return new_team

# Cập nhật đội tuyển
def update_team(db: Session, team_id: int, team: TeamUpdate):
    find_team = db.query(Teams).filter(Teams.id == team_id).first()

    if find_team:
        find_team.country_name = team.country_name
        find_team.coach_name = team.coach_name
        find_team.group_name = team.group_name
        find_team.points = team.points

        db.commit()
        db.refresh(find_team)

    return find_team

# Xóa đội tuyển
def delete_team(db: Session, team_id: int):
    find_team = db.query(Teams).filter(Teams.id == team_id).first()

    if find_team:
        db.delete(find_team)
        db.commit()

    return find_team

# Tìm kiếm đội tuyển theo bảng đấu
def search_team_by_group(db: Session, keyword: str):
    return db.query(Teams).filter(Teams.group_name.like(f'%{keyword}%')).all()

# Sắp xếp đội tuyển theo điểm số
def sort_teams_by_points(db: Session, order: str = 'desc'):
    if order == 'asc':
        return db.query(Teams).order_by(asc(Teams.points)).all()
    
    return db.query(Teams).order_by(desc(Teams.points)).all()