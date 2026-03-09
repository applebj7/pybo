from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404
from django.db.models import Q, Count, F

from ..models import Question, Category, Comment


def index(request):
    print(f"********* call [index] *********")
    print(f"request = {request}")
    kw              = request.GET.get('kw', '')         # 검색어
    filterVal       = request.GET.get('filter', '')     # 정렬 콤보박스
    # 카테고리 ID
    category_get_id = request.GET.get('category', 1)    # base.html
    category_id     = request.GET.get('category_id','') # question_list.html

    if category_id:
        category_get_id = int(category_id)
    category        = Category.objects.get(id=int(category_get_id))
    question_list   = Question.objects.order_by('-create_date')    # - 는 역방향 정렬을 의미(=최신순)

    if int(category_get_id) != 1 and category_get_id != '':
        question_list = question_list.filter(category__id__icontains=category_get_id).order_by('-create_date')

    # 좌측 카테고리 영역
    category_list   = Category.objects.all()

    # 우측 인기글 영역(질문 조회수 + 답변수 + 댓글수)
    popular_list = (
        Question.objects
        .annotate(answer_count=Count('answers', distinct=True))
        .annotate(comment_count=Count('answers__comments', distinct=True))
        .annotate(score=F('viewCount') + F('answer_count') + F('comment_count'))
        .order_by('-score')[:5]
    )

    if kw:
        question_list = question_list.filter(
            Q(subject__icontains=kw) |                  # 제목
            Q(content__icontains=kw) |                  # 내용
            Q(answer__content__icontains=kw) |          # 답변 내용
            Q(author__username__icontains=kw)|          # 질문 글쓴이
            Q(answer__author__username__icontains=kw)   # 답변 글쓴이
        ).distinct()
    if filterVal != '':
        if filterVal == 'replied':
            question_list = question_list.annotate(answerCnt=Count('answers')).order_by('-answerCnt','-create_date')
        elif filterVal == 'recommend':
            question_list = question_list.annotate(voteCnt=Count('voter')).order_by('-voteCnt', '-create_date')
    # 페이징
    page            = request.GET.get('page', '1')  # 페이지
    paginator       = Paginator(question_list, 10)     # 페이지당 보여줄 목록갯수 설정
    page_obj        = paginator.get_page(page)

    context         = {'question_list': page_obj , 'page': page,'kw': kw, 'filterVal': filterVal
                        , 'category_list':category_list, 'popular_list':popular_list, 'category':category}

    # tests = question_list.annotate(answerCnt=Count('answer')).order_by('-answerCnt','-create_date')
    # for test in tests:
    #     print(f"title : {test.subject}, vote : {test.voter.count()}, answer : {test.answer_set.count()}")

    return render(request, 'pybo/question_list.html', context)

def detail(request, question_id):
    print(f"********* call [detail] *********")
    print(f"request = {request}")
    question = get_object_or_404(Question, pk=question_id)

    answer_list     = question.answers.all() # 질문을 참조하는 모든 답변 객체
    category_list   = Category.objects.all()
    # 인기글 TOP5 (질문 조회수 + 답변수 + 댓글수)
    popular_list = (
        Question.objects
        .annotate(answer_count=Count('answers', distinct=True))
        .annotate(comment_count=Count('answers__comments', distinct=True))
        .annotate(score=F('viewCount') + F('answer_count') + F('comment_count'))
        .order_by('-score')[:5]
    )

    # 페이징
    page = request.GET.get('page', '1')  # 페이지
    paginator = Paginator(answer_list, 3)   # 페이지당 보여줄 목록갯수 설정
    page_obj = paginator.get_page(page)
    # 조회수
    question.viewCount = question.viewCount + 1
    question.save()

    context = {'question': question, 'answer_list': page_obj, 'page': page, 'category_list':category_list, 'popular_list':popular_list}

    return render(request, 'pybo/question_detail.html', context)
