#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JourneyMerchantInfo(AlipayModel):
    ext_info: Optional[List[OrderExtInfo]] = None
    logo: Optional[str] = None
    name: Optional[str] = None
    short_name: Optional[str] = None
