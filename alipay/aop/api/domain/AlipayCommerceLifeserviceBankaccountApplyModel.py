#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceBankaccountApplyModel(AlipayModel):
    auto_brand_site: Optional[str] = None
    brand: Optional[str] = None
    pid: Optional[str] = None
    site: Optional[str] = None
