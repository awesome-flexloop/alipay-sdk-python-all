#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubRentRiskItem import SubRentRiskItem
from alipay.aop.api.domain.SubRentRiskResult import SubRentRiskResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentRiskResult(AlipayModel):
    record_id: Optional[str] = None
    risk_desc: Optional[str] = None
    risk_name: Optional[str] = None
    risk_rank: Optional[str] = None
    sub_rent_risk_result: Optional[SubRentRiskResult] = None
    sub_risk_result_list: Optional[List[SubRentRiskItem]] = None
