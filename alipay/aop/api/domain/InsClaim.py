#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ClaimProgress import ClaimProgress
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsClaim(AlipayModel):
    biz_data: Optional[str] = None
    claim_fee: Optional[str] = None
    claim_no: Optional[str] = None
    claim_pay_time: Optional[str] = None
    claim_progress: Optional[List[ClaimProgress]] = None
    claim_status: Optional[str] = None
    out_request_no: Optional[str] = None
    reject_reason: Optional[str] = None
    trade_no: Optional[str] = None
