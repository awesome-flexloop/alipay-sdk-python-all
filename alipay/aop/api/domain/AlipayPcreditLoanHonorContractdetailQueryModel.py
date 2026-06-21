#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanHonorContractdetailQueryModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    channel_customer_id: Optional[str] = None
    contract_id: Optional[str] = None
    loan_apply_no: Optional[str] = None
    open_id: Optional[str] = None
    out_trace_id: Optional[str] = None
    pre_consult_id: Optional[str] = None
    product_code: Optional[str] = None
    request_source: Optional[str] = None
    type: Optional[str] = None
