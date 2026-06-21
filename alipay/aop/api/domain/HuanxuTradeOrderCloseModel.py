#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HuanxuTradeOrderCloseModel(AlipayModel):
    payment_id: Optional[str] = None
