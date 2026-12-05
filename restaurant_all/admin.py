from django.contrib import admin
from restaurant_all.models import (
    ClientProfile,
    Dish,
    DishRating,
    Order,
    OrderItem,
)


@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "is_available")
    list_editable = ("category", "is_available")
    search_fields = ("name", "description")


@admin.register(DishRating)
class DishRatingAdmin(admin.ModelAdmin):
    list_display = ("dish", "user", "score", "comment_preview")
    list_filter = ("dish", "score")
    search_fields = (
        "dish__name",
        "user__username",
        "user__email",
        "user__first_name",
        "user__last_name",
        "comment",
    )
    autocomplete_fields = ("dish", "user")
    list_select_related = ("dish", "user")
    list_per_page = 25

    fieldsets = (
        ("Відгук гостя", {
            "fields": ("dish", "user", "score", "comment"),
        }),
    )

    @admin.display(description="Відгук")
    def comment_preview(self, obj):
        if not obj.comment:
            return "—"
        return obj.comment[:80] + ("…" if len(obj.comment) > 80 else "")


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    autocomplete_fields = ("dish",)
    fields = ("dish", "quantity", "unit_price")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "customer",
        "user",
        "phone",
        "payment_method",
        "total_price",
        "created_at",
    )
    list_filter = ("user", "payment_method", "created_at")
    search_fields = (
        "id",
        "customer_name",
        "phone",
        "address",
        "user__username",
        "user__email",
        "user__first_name",
        "user__last_name",
    )
    autocomplete_fields = ("user",)
    list_select_related = ("user",)
    date_hierarchy = "created_at"
    list_per_page = 25
    inlines = (OrderItemInline,)
    readonly_fields = ("created_at",)

    fieldsets = (
        ("Замовник", {
            "fields": ("user", "customer_name", "phone", "address"),
        }),
        ("Замовлення", {
            "fields": ("payment_method", "comment", "total_price", "created_at"),
        }),
    )

    @admin.display(description="Користувач / отримувач", ordering="customer_name")
    def customer(self, obj):
        return obj.customer_name or obj.user or "—"


@admin.register(ClientProfile)
class ClientProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone")
    search_fields = (
        "phone",
        "user__username",
        "user__email",
        "user__first_name",
        "user__last_name",
    )
    autocomplete_fields = ("user",)
