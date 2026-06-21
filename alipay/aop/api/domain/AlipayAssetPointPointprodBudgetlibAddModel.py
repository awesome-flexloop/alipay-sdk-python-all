#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetPointPointprodBudgetlibAddModel(AlipayModel):
    amount: Optional[str] = None
    budget_code: Optional[str] = None
    contract_pid: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    order_no: Optional[str] = None
    point_lib_id: Optional[str] = None
