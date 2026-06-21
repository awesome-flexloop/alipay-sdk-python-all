#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RightNoSendList(AlipayModel):
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    gift_prod_code: Optional[str] = None
    right_no: Optional[str] = None
    send_flow_no: Optional[str] = None
    send_sum_insured: Optional[str] = None
    success: Optional[str] = None
