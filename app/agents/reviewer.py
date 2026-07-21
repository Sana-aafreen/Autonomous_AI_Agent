from app.schemas.context import ExecutionContext
from app.services.reviewer import ReviewService


class ReviewerAgent:

    def __init__(self):
        self.reviewer = ReviewService()

    def run(
        self,
        context: ExecutionContext
    ) -> ExecutionContext:

        review = self.reviewer.review_document(
            context.content
        )

        context.review_status = review["status"]
        context.review_feedback = review["feedback"]

        return context