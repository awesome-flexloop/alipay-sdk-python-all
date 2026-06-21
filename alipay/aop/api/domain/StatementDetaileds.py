#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StatementDetaileds(AlipayModel):
    adjust_days_quantity: Optional[str] = None
    asset_id: Optional[str] = None
    bill_days_quantity: Optional[str] = None
    bill_end_date: Optional[str] = None
    bill_start_date: Optional[str] = None
    daily_contract_price: Optional[str] = None
    enter_time: Optional[str] = None
    exit_time: Optional[str] = None
    freight_contract_price: Optional[str] = None
    maintenance_amount: Optional[str] = None
    month_contract_price: Optional[str] = None
    real_days_quantity: Optional[str] = None
    receivable_freight: Optional[str] = None
    refit_amount: Optional[str] = None
    rent_amount: Optional[str] = None
    summary_amount: Optional[str] = None
