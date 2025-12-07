from django.http import FileResponse
from ninja import Router
from .schemas import LinksSchema, UpdateLinkSchema
from .models import Links, Clicks
from django.shortcuts import get_object_or_404, redirect
import qrcode
from io import BytesIO


shortener_router = Router()

@shortener_router.post('create/', response={200: LinksSchema, 409:dict})
def create(request, link_schema: LinksSchema):


    data = link_schema.to_model_data()
    token = data['token']
    redirect_link = data['redirect_link']
    expiration_time = data['expiration_time']
    max_uniques_cliques = data['max_uniques_cliques']

    if token and Links.objects.filter(token=token).exists():
        return 409, {'error':'Token já existe, use outro'}
    link = Links(
        redirect_link=redirect_link,
        expiration_time=expiration_time,
        max_uniques_cliques=max_uniques_cliques,
        token=token
    )
    link.save()
    return  200, LinksSchema.from_model(link)

@shortener_router.get('/{token}', response={200: None, 404:dict})
def redirect_link(request, token):
    link = get_object_or_404(Links, token=token, active=True)

    if link.exepired():
        return 404, {'error':'Link expirado'}
    
    unique_clicks = Clicks.objects.filter(link=link).values('ip').distinct().count()
    if link.max_uniques_cliques and unique_clicks >= link.max_uniques_cliques:
        return 404, {'error':'Link expirado'}

    click= Clicks(
      link=link,
      ip=request.META['REMOTE_ADDR']  
    )
    click.save()
    
    return redirect(link.redirect_link)

@shortener_router.put('/{link_id}/', response={200: UpdateLinkSchema, 409:dict})
def update_link(request, link_id:int, link_schema:  UpdateLinkSchema ):
        link = get_object_or_404(Links, id=link_id )
        data = link_schema.dict()
        token = data['token']
        if token and Links.objects.filter(token=token).exclude(id=link_id).exists():
            return 409, {'error':'Token já existe, use outro'}
        
        for fields, value in data.items():
            if value:
                 setattr(link, fields, value)

        link.save()         
        return 200, link

@shortener_router.get('/stat/{link_id}/', response={200:dict})
def statistics(request, link_id:int):
     link = get_object_or_404(Links, id=link_id)
     uniques_clicks = Clicks.objects.filter(link=link).values('ip').distinct().count()
     total_clicks = Clicks.objects.filter(link=link).values('ip').count()

     return 200, {'cliques_Unicos':uniques_clicks, 'total_de_cliques':total_clicks}


def get_api_url(request, token):
     scheme = request.scheme
     host = request.get_host()
     return f"{scheme}://{host}/{token}"

@shortener_router.get("qrcode/{link_id}/")
def getQrcode(request, link_id: int):
    link = get_object_or_404(Links, id=link_id)

    qr = qrcode.QRCode(version=1, box_size=10, border=1)
    qr.add_data(link.redirect_link)
    qr.make(fit=True)

    content = BytesIO()
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(content, format="PNG")
    content.seek(0)

    return FileResponse(content, filename="qrcode.png")

