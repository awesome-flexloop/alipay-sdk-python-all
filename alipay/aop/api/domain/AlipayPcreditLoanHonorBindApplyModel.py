#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanHonorBindApplyModel(AlipayModel):
    agreement_consult_serial_no: Optional[str] = None
    alipay_user_id: Optional[str] = None
    api_model_score_map: Optional[str] = None
    api_user_tag_map: Optional[str] = None
    channel_customer_id: Optional[str] = None
    open_id: Optional[str] = None
    out_trace_id: Optional[str] = None
    product_code: Optional[str] = None
    request_source: Optional[str] = None
    risk_info: Optional[str] = None
    verify_callback_url: Optional[str] = None
