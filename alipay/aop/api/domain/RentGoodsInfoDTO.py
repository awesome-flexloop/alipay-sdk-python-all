#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentGoodsInfoDTO(AlipayModel):
    item_value: Optional[str] = None
    rent_model: Optional[str] = None
    supervised: Optional[str] = None
