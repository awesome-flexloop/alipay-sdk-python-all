#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceModelContent import InvoiceModelContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceSycnModel(AlipayModel):
    invoice_info: Optional[List[InvoiceModelContent]] = None
    m_short_name: Optional[str] = None
    sub_m_short_name: Optional[str] = None
