#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DutyResidueAmount(AlipayModel):
    benefit_detail: Optional[str] = None
    claim_count: Optional[str] = None
    claim_duty_code: Optional[str] = None
    claim_duty_name: Optional[str] = None
    claim_times_100_percent: Optional[str] = None
    duty_deductible_excess: Optional[str] = None
    duty_init_amount: Optional[str] = None
    duty_residue_amount: Optional[str] = None
    ext_info: Optional[str] = None
    item_self_annual_payment_remain: Optional[str] = None
    parent_claim_duty_code: Optional[str] = None
    remark: Optional[str] = None
    remark_en: Optional[str] = None
    self_ratio: Optional[str] = None
    single_deductible: Optional[str] = None
    sub_quota: Optional[str] = None
    unit: Optional[str] = None
    used_times: Optional[str] = None
    waiting_period: Optional[str] = None
