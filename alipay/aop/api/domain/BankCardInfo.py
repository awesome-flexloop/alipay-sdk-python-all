#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BankCardInfo(AlipayModel):
    bank_branch_name: Optional[str] = None
    card_name: Optional[str] = None
    card_no: Optional[str] = None
