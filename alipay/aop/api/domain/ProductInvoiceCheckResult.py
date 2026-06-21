#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductInvoiceCheckResult(AlipayModel):
    check_code: Optional[str] = None
    check_time: Optional[str] = None
    code: Optional[str] = None
    message: Optional[str] = None
