# -*- coding: utf-8 -*-
# from odoo import http


# class EmployeeModified(http.Controller):
#     @http.route('/employee_modified/employee_modified', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/employee_modified/employee_modified/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('employee_modified.listing', {
#             'root': '/employee_modified/employee_modified',
#             'objects': http.request.env['employee_modified.employee_modified'].search([]),
#         })

#     @http.route('/employee_modified/employee_modified/objects/<model("employee_modified.employee_modified"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('employee_modified.object', {
#             'object': obj
#         })

