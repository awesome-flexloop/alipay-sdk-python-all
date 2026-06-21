#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditTradePayBusinessParams(AlipayModel):
    credit_biz_params: Optional[str] = None
