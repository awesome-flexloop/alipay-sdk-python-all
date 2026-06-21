#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ForwardFeedbackOrderRequest(AlipayModel):
    feedback_desc: Optional[str] = None
    feedback_type: Optional[str] = None
    out_order_id: Optional[str] = None
    self_order_id: Optional[str] = None
