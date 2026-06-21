#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceContactInfo(AlipayModel):
    contact_addr: Optional[str] = None
    contact_mail: Optional[str] = None
    contact_mobile: Optional[str] = None
    contact_name: Optional[str] = None
