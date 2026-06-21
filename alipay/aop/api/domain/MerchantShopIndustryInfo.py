#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantShopIndustryInfo(AlipayModel):
    info_code: Optional[str] = None
    info_value: Optional[str] = None
