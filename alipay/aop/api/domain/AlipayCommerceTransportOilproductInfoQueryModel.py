#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportOilproductInfoQueryModel(AlipayModel):
    agent: Optional[str] = None
    ext_info: Optional[str] = None
    shop_id: Optional[str] = None
