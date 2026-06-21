#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountCashpoolStatusModifyModel(AlipayModel):
    adjust_status: Optional[str] = None
    cash_pool_id: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
