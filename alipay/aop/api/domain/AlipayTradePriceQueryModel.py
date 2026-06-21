#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradePriceQueryModel(AlipayModel):
    price_id: Optional[str] = None
    query_options: Optional[str] = None
