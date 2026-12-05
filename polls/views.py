from rest_framework.authentication import TokenAuthentication
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.db import IntegrityError, transaction
from django.contrib.auth import authenticate

from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.authtoken.models import Token

from .models import Poll, Option, Vote
from .serializers import UserRegistrationSerializer


@api_view(['GET'])
def poll_list(request):
    polls = Poll.objects.filter(is_active=True)

    data = []

    for poll in polls:
        options = []

        for option in poll.options.all():
            options.append({
                'id': option.id,
                'label': option.label
            })

        data.append({
            'id': poll.id,
            'question': poll.question,
            'options': options
        })

    return Response(data, status=status.HTTP_200_OK)


@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def cast_vote(request):
    poll_id = request.data.get('poll_id')
    option_id = request.data.get('option_id')

    if not poll_id or not option_id:
        return Response(
            {'error': 'Poll ID and option ID are required.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    poll = get_object_or_404(Poll, id=poll_id)

    if not poll.is_active:
        return Response(
            {'error': 'This poll is closed.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if poll.closes_at and timezone.now() >= poll.closes_at:
        return Response(
            {'error': 'The voting period has ended.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    option = get_object_or_404(
        Option,
        id=option_id,
        poll=poll
    )

    try:
        with transaction.atomic():
            Vote.objects.create(
                poll=poll,
                option=option,
                user=request.user
            )

    except IntegrityError:
        return Response(
            {'error': 'You have already voted in this poll.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    return Response(
        {'message': 'Your vote was recorded successfully.'},
        status=status.HTTP_201_CREATED
    )


@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def poll_results(request, poll_id):
    poll = get_object_or_404(Poll, id=poll_id)

    has_voted = Vote.objects.filter(
        poll=poll,
        user=request.user
    ).exists()

    is_creator = poll.created_by == request.user

    if not has_voted and not is_creator:
        return Response(
            {'error': 'You must vote before viewing the results.'},
            status=status.HTTP_403_FORBIDDEN
        )

    total_votes = poll.votes.count()

    results = []

    for option in poll.options.all():
        votes_count = option.votes.count()

        percentage = (
            (votes_count / total_votes) * 100
            if total_votes > 0 else 0
        )

        results.append({
            'option': option.label,
            'votes': votes_count,
            'percentage': round(percentage, 2)
        })

    return Response({
        'poll': poll.question,
        'total_votes': total_votes,
        'results': results
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
@authentication_classes([])
def register_user(request):
    serializer = UserRegistrationSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            {'message': 'User registered successfully.'},
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@csrf_exempt
@api_view(['POST'])
@authentication_classes([])
def login_user(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
          return Response(
        {'error': 'Username and password are required.'},
        status=status.HTTP_400_BAD_REQUEST
    )

    user = authenticate(
        username=username,
        password=password
    )

    if user is not None:
        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'message': 'Login successful.',
            'token': token.key,
            'username': user.username
        }, status=status.HTTP_200_OK)

    return Response(
        {'error': 'Invalid username or password.'},
        status=status.HTTP_401_UNAUTHORIZED
    )


def login_page(request):
    return render(request, 'polls/login.html')
def register_page(request):
    return render(request, 'polls/register.html')
def dashboard_page(request):
    return render(request, 'polls/dashboard.html')
@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def create_poll(request):
    question = request.data.get('question')
    options = request.data.get('options')

    if not question or not question.strip():
        return Response(
            {'error': 'Poll question is required.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if not isinstance(options, list) or len(options) < 2:
        return Response(
            {'error': 'At least two options are required.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    options = [option.strip() for option in options if isinstance(option, str) and option.strip()]

    if len(options) < 2:
        return Response(
            {'error': 'Please provide at least two valid options.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    with transaction.atomic():
        poll = Poll.objects.create(
            question=question.strip(),
            created_by=request.user
        )

        for option in options:
            Option.objects.create(
                poll=poll,
                label=option
            )

    return Response(
        {
            'message': 'Poll created successfully.',
            'poll_id': poll.id,
            'question': poll.question
        },
        status=status.HTTP_201_CREATED
    )
def create_poll_page(request):
    return render(request, 'polls/create_poll.html')