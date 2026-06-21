#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMallOrderConfirmModel(AlipayModel):
    order_id: Optional[str] = None
    purchase_order_id: Optional[str] = None
