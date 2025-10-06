import logging
from odoo import http
from odoo.http import Response

_logger = logging.getLogger(__name__)
_logger.warning("### hello_jb: controller imported")

class HelloJB(http.Controller):
    @http.route('/hello', auth='public', type='http')
    def hello(self, **kw):
        return Response("Hello Jérémy", content_type='text/plain; charset=utf-8')


