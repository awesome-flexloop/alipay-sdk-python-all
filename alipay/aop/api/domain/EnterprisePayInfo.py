#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnterprisePayInfo(AlipayModel):
    biz_info: Optional[str] = None
    invoice_amount: Optional[str] = None
    is_use_enterprise_pay: Optional[str] = None
