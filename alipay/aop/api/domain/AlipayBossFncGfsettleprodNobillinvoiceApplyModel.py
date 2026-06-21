#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceLineInfoOrder import InvoiceLineInfoOrder
from alipay.aop.api.domain.UserInvoiceInfoOrder import UserInvoiceInfoOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodNobillinvoiceApplyModel(AlipayModel):
    audit_staff: Optional[str] = None
    biz_id: Optional[str] = None
    biz_no: Optional[str] = None
    can_link: Optional[str] = None
    inst_id: Optional[str] = None
    invoice_line_list: Optional[List[InvoiceLineInfoOrder]] = None
    invoice_material: Optional[str] = None
    invoice_note: Optional[str] = None
    invoice_type: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    operator_domain_name: Optional[str] = None
    order_way: Optional[str] = None
    user_invoice_info: Optional[UserInvoiceInfoOrder] = None
