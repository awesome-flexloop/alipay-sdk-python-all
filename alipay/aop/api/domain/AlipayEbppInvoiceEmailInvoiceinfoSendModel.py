#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EmailInvoiceInfo import EmailInvoiceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceEmailInvoiceinfoSendModel(AlipayModel):
    email_address: Optional[str] = None
    email_invoice_info_list: Optional[List[EmailInvoiceInfo]] = None
    out_email_id: Optional[str] = None
