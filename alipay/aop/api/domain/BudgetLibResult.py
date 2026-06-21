#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BudgetLibResult(AlipayModel):
    alert_money: Optional[str] = None
    alert_status: Optional[str] = None
    auto_delay: Optional[str] = None
    balance: Optional[str] = None
    budget_code: Optional[str] = None
    budget_name: Optional[str] = None
    contract_pid: Optional[str] = None
    create_time: Optional[str] = None
    delay_notice: Optional[str] = None
    end_time: Optional[str] = None
    fund_source: Optional[str] = None
    memo: Optional[str] = None
    operate_channel: Optional[str] = None
    operator: Optional[str] = None
    point_lib_id: Optional[str] = None
    product_code: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    status_code: Optional[str] = None
    total_amount: Optional[str] = None
