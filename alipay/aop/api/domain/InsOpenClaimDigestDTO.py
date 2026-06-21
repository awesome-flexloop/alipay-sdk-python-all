#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsOpenClaimDigestDTO(AlipayModel):
    claim_apply_time: Optional[str] = None
    claim_assess_time: Optional[str] = None
    claim_cancel_time: Optional[str] = None
    claim_fee: Optional[str] = None
    claim_no: Optional[str] = None
    claim_record_time: Optional[str] = None
    claim_report_no: Optional[str] = None
    claim_status: Optional[str] = None
    fund_result_code: Optional[str] = None
    fund_result_desc: Optional[str] = None
    fund_status: Optional[str] = None
    out_biz_no: Optional[str] = None
    policy_no: Optional[str] = None
    product_code: Optional[str] = None
    reject_reason: Optional[str] = None
