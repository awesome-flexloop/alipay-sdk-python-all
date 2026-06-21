#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PosOrderKey import PosOrderKey
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringOrderPayCancelModel(AlipayModel):
    out_pay_no: Optional[str] = None
    pos_order_key: Optional[PosOrderKey] = None
