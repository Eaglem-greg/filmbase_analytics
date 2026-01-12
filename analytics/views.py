from django.shortcuts import render, redirect
from django.db.models import Count
from django.utils.dateparse import parse_date
from django.utils import timezone
from datetime import time
from .models import PageView
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import json
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

def top_pages_view(request):
    start_str = request.GET.get('start')
    end_str = request.GET.get('end')
    top_pages = []

    if start_str and end_str:
        start_date = parse_date(start_str)
        end_date = parse_date(end_str)

        if start_date is not None and end_date is not None:
            start_dt = timezone.make_aware(
                timezone.datetime.combine(start_date, time.min)
            )
            end_dt = timezone.make_aware(
                timezone.datetime.combine(end_date, time.max)
            )

            top_pages = (
                PageView.objects
                .filter(method_http='GET', viewed_at__range=(start_dt, end_dt))
                .values('url')
                .annotate(view_count=Count('id'))
                .order_by('-view_count')[:10]
            )

    return render(request, 'analytics/top_pages.html', {
        'top_pages': top_pages,
        'start': start_str,
        'end': end_str,
    })

@csrf_exempt
@require_POST
def log_screen_resolution(request):
    try:
        data = json.loads(request.body)
        width = data.get('width')
        height = data.get('height')
        current_url = data.get('url')

        if not width or not height or not current_url:
            return JsonResponse({'error': 'Missing data'}, status=400)
        
        session_key = request.session.session_key
        if not session_key:
            return JsonResponse({'error': 'No session'}, status=400)

        page_view = PageView.objects.filter(
            session_key=session_key,
            url=current_url
        ).order_by('-viewed_at').first()

        if page_view:
            page_view.width = width
            page_view.height = height
            page_view.save()

        return JsonResponse({'status': 'ok'})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)
@login_required(login_url='/auth/login/')
def pageview_list_view(request):
    if not request.user.is_staff:
        return redirect('home')
    page_views = PageView.objects.order_by('-viewed_at')
    paginator = Paginator(page_views, 50) 
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'analytics/pageview_list.html', {'page_obj': page_obj})