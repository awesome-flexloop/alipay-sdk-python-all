#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetPointPointprodBudgetlibModifyModel(AlipayModel):
    budget_code: Optional[str] = None
    contract_pid: Optional[str] = None
    end_time: Optional[str] = None
    point_lib_id: Optional[str] = None
    start_time: Optional[str] = None
