#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpPersonecomshopDetailQueryModel(AlipayModel):
    auth_id: Optional[str] = None
    business_key: Optional[str] = None
    company_key: Optional[str] = None
    merchant_request_id: Optional[str] = None
    product_code: Optional[str] = None
