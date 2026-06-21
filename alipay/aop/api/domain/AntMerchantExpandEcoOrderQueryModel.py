#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandEcoOrderQueryModel(AlipayModel):
    busi_platform: Optional[str] = None
    eco_code: Optional[str] = None
    out_order_id: Optional[str] = None
    shop_code: Optional[str] = None
