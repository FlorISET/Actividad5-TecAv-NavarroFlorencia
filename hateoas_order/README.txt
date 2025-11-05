ORDENES CON HATEOAS (DJANGO REST FRAMEWORK)\
\
FUNCIONALIDADES:\
- Recurso: Order (orden de compra)\
- Campo 'status': Pending, Paid, Cancelled\
- HATEOAS: enlaces cambian seg\'fan estado\
\
ENLACES POR ESTADO:\
- Pending    
\f1 \uc0\u8594 
\f0  pay (POST), cancel (DELETE)\
- Paid       
\f1 \uc0\u8594 
\f0  track_shipment (GET), refund (POST)\
- Cancelled  
\f1 \uc0\u8594 
\f0  solo self y list_all\
\
EJECUTAR:\
1. python3 manage.py migrate\
2. python3 manage.py runserver\
3. Abrir: http://127.0.0.1:8000/api/orders/\
\
 Pruebe con curl o navegador.}