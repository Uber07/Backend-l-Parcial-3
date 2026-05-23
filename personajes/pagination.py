from rest_framework.pagination import PageNumberPagination

class PersonajePagination(PageNumberPagination):
    page_size = 3                      # por defecto 3 resultados
    page_size_query_param = 'page_size'  # permite ?page_size=5
    max_page_size = 100