#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNordermaterialsapplyShopQueryModel(AlipayModel):
    apply_id: Optional[str] = None
    shop_order_no: Optional[str] = None
