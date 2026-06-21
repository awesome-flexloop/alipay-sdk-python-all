#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaidOuterCardCycleSellConfDTO(AlipayModel):
    cycle_selling_url: Optional[str] = None
    cycle_type: Optional[str] = None
    support_cycle_sell: Optional[str] = None
