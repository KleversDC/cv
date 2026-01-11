import base64
from django.core.files.base import ContentFile
from PIL import Image
import io

def create_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES)

        if form.is_valid():
            category = form.save(commit=False)

            cropped = request.POST.get('cropped_image')
            if cropped:
                format, imgstr = cropped.split(';base64,')
                ext = format.split('/')[-1]

                image_data = ContentFile(
                    base64.b64decode(imgstr),
                    name=f'category.{ext}'
                )
                category.image = image_data

            category.save()
            return redirect('categories')
