from django import forms

class ProductSearchForm(forms.Form):
    query = forms.CharField(required=False, label='Search')
    min_price = forms.DecimalField(required=False, label='Min Price')
    max_price = forms.DecimalField(required=False, label='Max Price')
    is_available = forms.ChoiceField(
        required=False,
        choices=[('', 'All'), ('1', 'Available'), ('0', 'Unavailable')],
        label='Availability'
    )
