#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportParkingGoodsQueryModel(AlipayModel):
    goods_id: Optional[str] = None
    out_id: Optional[str] = None
    parking_id: Optional[str] = None
