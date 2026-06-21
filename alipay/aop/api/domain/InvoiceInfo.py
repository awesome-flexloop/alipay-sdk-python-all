#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InvoiceKeyInfo import InvoiceKeyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceInfo(AlipayModel):
    details: Optional[str] = None
    key_info: Optional[InvoiceKeyInfo] = None
