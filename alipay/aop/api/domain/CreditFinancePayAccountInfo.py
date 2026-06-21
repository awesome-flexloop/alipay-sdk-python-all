#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditFinancePayAccountInfo(AlipayModel):
    account_ext: Optional[str] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
