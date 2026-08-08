from rest_framework.decorators import api_view  
from rest_framework.response import Response
from .redis_client import client


@api_view(["GET"])
def test_api(request):

    ip = request.META.get("REMOTE_ADDR")
    key = f"rate_limit:{ip}"
    LIMIT = 5
    count = client.incr(key)
    if count == 1:
        client.expire(key, 60)
    

    if count > LIMIT:
        return Response(
            {"error": "Rate limit exceeded"},
            status=429
        )

    print(count)
    
    
    return Response({

            "Message": "API is working",
            "IP": ip
    })