#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataInquiryorderevaluateSyncModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_order_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    evaluate_content: Optional[str] = None
    evaluate_label: Optional[str] = None
    evaluate_score: Optional[str] = None
    evaluate_time: Optional[str] = None
    merchant_user_id: Optional[str] = None
    open_status: Optional[str] = None
    out_order_id: Optional[str] = None
    platform_code: Optional[str] = None
