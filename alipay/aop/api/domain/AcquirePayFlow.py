#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AcquirePayFlowShopInfo import AcquirePayFlowShopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AcquirePayFlow(AlipayModel):
    shop_list: Optional[List[AcquirePayFlowShopInfo]] = None
    shop_num: Optional[str] = None
