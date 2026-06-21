#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanHonorCertCheckModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    channel_customer_id: Optional[str] = None
    ctf_code: Optional[str] = None
    open_id: Optional[str] = None
    out_trace_id: Optional[str] = None
    product_code: Optional[str] = None
    real_name: Optional[str] = None
    request_source: Optional[str] = None
