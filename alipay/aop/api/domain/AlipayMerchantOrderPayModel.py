#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantOrderPayModel(AlipayModel):
    order_id: Optional[str] = None
    payment_biz_type: Optional[str] = None
    related_payment_no: Optional[str] = None
