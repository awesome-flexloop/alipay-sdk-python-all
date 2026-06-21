#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpRegionalfinanceCreditchangesyncNotifyModel(AlipayModel):
    financial_product_code: Optional[str] = None
    merchant_request_id: Optional[str] = None
    notify_content: Optional[str] = None
