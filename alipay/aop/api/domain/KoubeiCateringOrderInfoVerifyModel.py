#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringOrderInfoVerifyModel(AlipayModel):
    shop_id: Optional[str] = None
    verify_order_id: Optional[str] = None
