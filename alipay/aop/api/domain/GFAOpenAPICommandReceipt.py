#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GFAOpenAPICommandReceipt(AlipayModel):
    ext_info: Optional[str] = None
    receipt_status: Optional[str] = None
