#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubOrderVO(AlipayModel):
    premium: Optional[str] = None
    sub_order_no: Optional[str] = None
    total_premium: Optional[str] = None
