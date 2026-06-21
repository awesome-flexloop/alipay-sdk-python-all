#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountCashpoolAllocaterulePayModel(AlipayModel):
    cash_pool_id: Optional[str] = None
    operator: Optional[str] = None
    rule_group_id: Optional[str] = None
