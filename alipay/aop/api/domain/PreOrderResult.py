#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PreOrderResult(AlipayModel):
    app_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    result_code: Optional[str] = None
    success: Optional[str] = None
