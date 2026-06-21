#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCertificateOrderRefundconfirmcommitModel(AlipayModel):
    certificate_id: Optional[str] = None
    code: Optional[str] = None
    order_id: Optional[str] = None
    reason: Optional[str] = None
    refund_order_id: Optional[str] = None
    result: Optional[str] = None
    user_id: Optional[str] = None
    user_open_id: Optional[str] = None
