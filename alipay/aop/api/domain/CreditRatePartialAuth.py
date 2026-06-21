#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditRatePartialAuth(AlipayModel):
    cr_max_rank: Optional[str] = None
    cr_min_rank: Optional[str] = None
