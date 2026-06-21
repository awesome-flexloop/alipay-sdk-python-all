#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CarfinLendServiceInfo import CarfinLendServiceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LendDrawdown(AlipayModel):
    fin_drawdown_no: Optional[str] = None
    fin_org: Optional[str] = None
    fund_rate: Optional[str] = None
    loan_amt: Optional[str] = None
    loan_date: Optional[str] = None
    loan_rate: Optional[str] = None
    loan_term: Optional[str] = None
    loan_term_unit: Optional[str] = None
    loan_type: Optional[str] = None
    mortgage_rate: Optional[str] = None
    org_drawdown_no: Optional[str] = None
    product_code: Optional[str] = None
    repay_type: Optional[str] = None
    service_fee_rate: Optional[str] = None
    service_info: Optional[CarfinLendServiceInfo] = None
    valuate_price: Optional[str] = None
