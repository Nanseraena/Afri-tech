from rest_framework.generics import RetrieveUpdateAPIView
from .serializers import ProfileSerializer
class ProfileView(RetrieveUpdateAPIView):
    serializer_class=ProfileSerializer
    def get_object(self):
        return self.request.user
