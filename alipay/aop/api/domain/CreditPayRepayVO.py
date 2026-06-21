#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayRepayVO(AlipayModel):
    first_merge_day: Optional[str] = None
    repay_day: Optional[str] = None
    repay_desc: Optional[str] = None
    repay_mode: Optional[str] = None
