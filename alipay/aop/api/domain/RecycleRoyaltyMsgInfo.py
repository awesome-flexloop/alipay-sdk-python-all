#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleRoyaltyMsgInfo(AlipayModel):
    amount: Optional[str] = None
    trans_in: Optional[str] = None
