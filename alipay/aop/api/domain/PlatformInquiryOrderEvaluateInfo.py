#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PlatformInquiryOrderEvaluateInfo(AlipayModel):
    evaluate_content: Optional[str] = None
    evaluate_label: Optional[str] = None
    evaluate_score: Optional[str] = None
    evaluate_time: Optional[str] = None
    open_status: Optional[str] = None
