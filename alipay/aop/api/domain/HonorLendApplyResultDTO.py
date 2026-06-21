#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.HonorLoanInfoDTO import HonorLoanInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorLendApplyResultDTO(AlipayModel):
    apply_no: Optional[str] = None
    apply_status: Optional[str] = None
    apply_time: Optional[str] = None
    channel_customer_id: Optional[str] = None
    institution_names: Optional[str] = None
    loan_info: Optional[HonorLoanInfoDTO] = None
    loan_source: Optional[str] = None
    out_order_no: Optional[str] = None
    refuse_msg: Optional[str] = None
    refuse_msg_data: Optional[str] = None
