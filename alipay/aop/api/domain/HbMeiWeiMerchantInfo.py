#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HbMeiWeishopInfo import HbMeiWeishopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HbMeiWeiMerchantInfo(AlipayModel):
    logo: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_name: Optional[str] = None
    shop_list: Optional[List[HbMeiWeishopInfo]] = None
