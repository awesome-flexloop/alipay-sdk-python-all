#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EstimateDishInfo(AlipayModel):
    dish_id: Optional[str] = None
    inventory: Optional[str] = None
    out_dish_id: Optional[str] = None
