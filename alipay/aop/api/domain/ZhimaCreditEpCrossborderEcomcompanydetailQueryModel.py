#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpCrossborderEcomcompanydetailQueryModel(AlipayModel):
    auth_id: Optional[str] = None
    company_key: Optional[str] = None
    product_code: Optional[str] = None
