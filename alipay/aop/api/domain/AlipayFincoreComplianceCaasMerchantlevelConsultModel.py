#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceCaasMerchantlevelConsultModel(AlipayModel):
    amount: Optional[str] = None
    app_name: Optional[str] = None
    app_token: Optional[str] = None
    biz_type: Optional[str] = None
    event_code: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_pid: Optional[str] = None
    order_count: Optional[str] = None
    request_id: Optional[str] = None
    uscc: Optional[str] = None
