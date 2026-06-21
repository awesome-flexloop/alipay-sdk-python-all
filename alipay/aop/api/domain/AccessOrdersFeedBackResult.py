#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccessOrdersFeedBackResult(AlipayModel):
    error_code: Optional[str] = None
    error_desc: Optional[str] = None
    feedback_id: Optional[str] = None
    order_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    success: Optional[str] = None
