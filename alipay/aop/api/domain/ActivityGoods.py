#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityGoods(AlipayModel):
    barcode: Optional[str] = None
    benefit_id: Optional[str] = None
    benefit_name: Optional[str] = None
    stock: Optional[str] = None
