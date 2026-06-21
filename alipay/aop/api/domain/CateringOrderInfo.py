#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CateringOrderInfo(AlipayModel):
    merchant_home_url: Optional[str] = None
    table_num: Optional[str] = None
