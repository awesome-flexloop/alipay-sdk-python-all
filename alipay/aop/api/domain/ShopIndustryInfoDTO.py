#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopIndustryInfoDTO(AlipayModel):
    first_industry: Optional[str] = None
    second_industry: Optional[str] = None
    third_industry: Optional[str] = None
