from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminOrReadOnly(BasePermission):
    """
    Admin — hamma narsani qila oladi.
    Oddiy user — faqat o'qiy oladi (GET, HEAD, OPTIONS).
    """
    def has_permission(self, request, view):
        # SAFE_METHODS = ('GET', 'HEAD', 'OPTIONS') — o'zgartirmaydigan so'rovlar
        if request.method in SAFE_METHODS:
            return True
        # O'zgartirish so'rovlari uchun faqat admin
        return request.user.is_staff


class IsModeratorOrAdmin(BasePermission):
    """
    Admin    → CRUD (hammasi)
    Moderator → GET + PUT + PATCH (o'chirish yo'q)
    Oddiy user → faqat GET
    """
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        # Admin — hamma narsa
        if request.user.is_staff:
            return True

        # Moderator — o'qish va yangilash
        if request.user.groups.filter(name='Moderator').exists():
            return request.method in SAFE_METHODS + ('PUT', 'PATCH')

        # Oddiy user — faqat o'qish
        return request.method in SAFE_METHODS