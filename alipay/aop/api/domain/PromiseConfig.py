#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromiseConfig(AlipayModel):
    action_operation_type: Optional[str] = None
    action_operation_value: Optional[str] = None
    button_buy: Optional[str] = None
    button_end: Optional[str] = None
    button_installment: Optional[str] = None
    button_postpone: Optional[str] = None
    button_repair: Optional[str] = None
    button_replace: Optional[str] = None
    fulfillment_days: Optional[str] = None
    merchant_service_phone: Optional[str] = None
    merchant_service_url: Optional[str] = None
    money_operation_type: Optional[str] = None
    money_operation_value: Optional[str] = None
    product_operation_type: Optional[str] = None
    product_operation_value: Optional[str] = None
