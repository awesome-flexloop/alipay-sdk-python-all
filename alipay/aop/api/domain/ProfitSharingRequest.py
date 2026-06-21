#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProfitSharingRequest(AlipayModel):
    alloc_account: Optional[str] = None
    alloc_amount: Optional[str] = None
