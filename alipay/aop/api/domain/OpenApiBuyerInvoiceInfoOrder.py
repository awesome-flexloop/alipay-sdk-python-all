#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiUserMailInfoOrder import OpenApiUserMailInfoOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiBuyerInvoiceInfoOrder(AlipayModel):
    addressing: Optional[str] = None
    auto: Optional[str] = None
    exceed_invoice_handle_way: Optional[str] = None
    invoice_title: Optional[str] = None
    qualification: Optional[str] = None
    registered_address: Optional[str] = None
    registered_phone_no: Optional[str] = None
    tax_no: Optional[str] = None
    taxpayer_start_date: Optional[str] = None
    taxpayer_type: Optional[str] = None
    user_id: Optional[str] = None
    user_mail_info_orders: Optional[List[OpenApiUserMailInfoOrder]] = None
