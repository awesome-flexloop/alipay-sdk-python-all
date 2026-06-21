#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArInvoiceReturnDetailOrder(AlipayModel):
    attach_urls: Optional[str] = None
    attch_type: Optional[str] = None
    auth: Optional[str] = None
    invoice_id: Optional[str] = None
    red_notice_no: Optional[str] = None
