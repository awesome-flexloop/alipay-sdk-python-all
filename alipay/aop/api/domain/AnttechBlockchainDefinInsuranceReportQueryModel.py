#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinInsuranceReportQueryModel(AlipayModel):
    business_code: Optional[str] = None
    parm: Optional[str] = None
    platform_access_type: Optional[str] = None
    platform_code: Optional[str] = None
    policy_no: Optional[str] = None
    product_code: Optional[str] = None
    report_no: Optional[str] = None
    report_trade_no: Optional[str] = None
    trade_no: Optional[str] = None
