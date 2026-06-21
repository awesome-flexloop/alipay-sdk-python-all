#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceWithholdTaskCloseModel(AlipayModel):
    out_trade_no: Optional[str] = None
    withhold_no: Optional[str] = None
