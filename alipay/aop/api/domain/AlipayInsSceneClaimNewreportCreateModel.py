#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsOrderInfo import InsOrderInfo
from alipay.aop.api.domain.InsPerson import InsPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneClaimNewreportCreateModel(AlipayModel):
    apply_reason: Optional[str] = None
    apply_result: Optional[str] = None
    beneficiary: Optional[InsPerson] = None
    biz_data: Optional[str] = None
    claim_fee: Optional[str] = None
    claim_report_reason: Optional[str] = None
    order_info: Optional[InsOrderInfo] = None
    out_biz_no: Optional[str] = None
    policy_no: Optional[str] = None
    prod_code: Optional[str] = None
    reporter: Optional[InsPerson] = None
