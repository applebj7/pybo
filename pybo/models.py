from django.db import models
from django.contrib.auth.models import User

# 카테고리
class Category(models.Model):
    author          = models.ForeignKey(User, on_delete=models.CASCADE, related_name='author_category')
    name            = models.CharField()        # 카테고리명
    create_date     = models.DateTimeField()    # 생성일시
# 질문
class Question(models.Model):
    author          = models.ForeignKey(User, on_delete=models.CASCADE, related_name='author_question')
    voter           = models.ManyToManyField(User, related_name='voter_question')   # 추천인
    category        = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='category')
    subject         = models.CharField(max_length=200)                              # 제목
    content         = models.TextField()                                            # 내용
    viewCount       = models.IntegerField()                                         # 조회수(2026.03.06 추가)
    create_date     = models.DateTimeField()                                        # 생성일시
    modify_date     = models.DateTimeField(null=True, blank=True)                   # 수정일시

    def __str__(self): # 프린트시 보여줄 대표값 설정
        return f"[{self.id}] {self.subject}"
# 답변
class Answer(models.Model):
    author          = models.ForeignKey(User, on_delete=models.CASCADE, related_name='author_answer')
    question        = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="answers") # 질문 참조키
    voter           = models.ManyToManyField(User, related_name='voter_answer') # 추천인
    content         = models.TextField()                                        # 내용
    create_date     = models.DateTimeField()                                    # 생성일시
    modify_date     = models.DateTimeField(null=True, blank=True)               # 수정일시
# 댓글
class Comment(models.Model):
    author          = models.ForeignKey(User, on_delete=models.CASCADE, related_name='author_comment')
    answer          = models.ForeignKey(Answer, on_delete=models.CASCADE, related_name="comments") # 답변 참조키
    content         = models.TextField()     # 내용
    create_date     = models.DateTimeField() # 생성일시

