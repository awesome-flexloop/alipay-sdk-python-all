#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PosOrderKey import PosOrderKey
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringOrderBillCancelModel(AlipayModel):
    action: Optional[str] = None
    cancel_time: Optional[str] = None
    pos_order_key: Optional[PosOrderKey] = None
