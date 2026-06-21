#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetPointPointprodBudgetlibCreateModel(AlipayModel):
    amount: Optional[str] = None
    budget_name: Optional[str] = None
    contract_pid: Optional[str] = None
    end_time: Optional[str] = None
    fund_source: Optional[str] = None
    memo: Optional[str] = None
    operate_channel: Optional[str] = None
    operator: Optional[str] = None
    order_no: Optional[str] = None
    point_lib_id: Optional[str] = None
    start_time: Optional[str] = None
    use_settle_tool: Optional[str] = None
