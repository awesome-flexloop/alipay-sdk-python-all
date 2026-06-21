#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ClaimStatusInfo(AlipayModel):
    claim_amount: Optional[str] = None
    pay_account_name: Optional[str] = None
    pay_time: Optional[str] = None
    status: Optional[str] = None
