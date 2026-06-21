#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountCashpoolCreateModel(AlipayModel):
    cash_pool_name: Optional[str] = None
    cash_pool_status: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
