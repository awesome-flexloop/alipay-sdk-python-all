#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceTitleInfo import InvoiceTitleInfo
from alipay.aop.api.domain.InvoiceUserMailInfoOrder import InvoiceUserMailInfoOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceTitle(AlipayModel):
    biz_app_id: Optional[str] = None
    invoice_title_info: Optional[InvoiceTitleInfo] = None
    invoice_user_mail_info_orders: Optional[List[InvoiceUserMailInfoOrder]] = None
