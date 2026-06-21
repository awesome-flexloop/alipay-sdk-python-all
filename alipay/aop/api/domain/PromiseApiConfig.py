#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromiseApiConfig(AlipayModel):
    fulfillment_days: Optional[str] = None
    merchant_service_phone: Optional[str] = None
    merchant_service_url: Optional[str] = None
    promise_operation_type: Optional[str] = None
    promise_operation_value: Optional[str] = None
