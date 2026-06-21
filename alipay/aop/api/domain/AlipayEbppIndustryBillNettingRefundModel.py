#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IndustryExtendField import IndustryExtendField
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryBillNettingRefundModel(AlipayModel):
    alipay_bill_no: Optional[str] = None
    industry_extend_field_list: Optional[List[IndustryExtendField]] = None
    memo: Optional[str] = None
    netting_amount: Optional[str] = None
    scene: Optional[str] = None
