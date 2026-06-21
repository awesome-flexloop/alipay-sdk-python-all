#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransOrderResult(AlipayModel):
    error_code: Optional[str] = None
    fail_reason: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    status: Optional[str] = None
