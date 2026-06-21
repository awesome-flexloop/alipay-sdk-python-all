#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentVoucherAvailableGoods(AlipayModel):
    goods_description: Optional[str] = None
    goods_ids: Optional[str] = None
    goods_name: Optional[str] = None
