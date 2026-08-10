from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.domain.user import User
from app.domain.reward_transaction import RewardTransaction
from app.application.reward_service import RewardService


router = APIRouter(
    prefix="/rewards",
    tags=["Rewards"]
)


class EarnRewardRequest(BaseModel):
    user_id: int
    amount: float = Field(gt=0)


@router.post("/earn")
def earn_reward(
    request: EarnRewardRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Check whether the requested user exists
    user = db.query(User).filter(
        User.id == request.user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    # Make sure the logged-in user is earning for their own account
    if current_user.id != request.user_id:
        raise HTTPException(
            status_code=403,
            detail="You can only earn rewards for your own account"
        )

    # Calculate reward points
    service = RewardService()
    points = service.calculate_points(request.amount)

    # Create reward transaction
    transaction = RewardTransaction(
        user_id=request.user_id,
        amount=request.amount,
        points_earned=points
    )

    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    return {
        "transaction_id": transaction.id,
        "user_id": request.user_id,
        "amount": request.amount,
        "points_earned": points
    }