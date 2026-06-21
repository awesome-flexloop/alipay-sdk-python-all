#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HonorRepayApplyTermDTO import HonorRepayApplyTermDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorRepayApplyResultDTO(AlipayModel):
    channel_customer_id: Optional[str] = None
    loan_apply_no: Optional[str] = None
    out_order_no: Optional[str] = None
    out_repay_no: Optional[str] = None
    repay_amount: Optional[str] = None
    repay_no: Optional[str] = None
    repay_result: Optional[str] = None
    repay_source: Optional[str] = None
    repay_status: Optional[str] = None
    repay_terms: Optional[List[HonorRepayApplyTermDTO]] = None
    repay_time: Optional[str] = None
