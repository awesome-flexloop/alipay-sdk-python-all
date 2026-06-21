#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GFAOpenAPICommandReceipt import GFAOpenAPICommandReceipt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GFAOpenAPICommand(AlipayModel):
    acceptance_id: Optional[str] = None
    amortize_receipt: Optional[GFAOpenAPICommandReceipt] = None
    command_consumer: Optional[str] = None
    command_id: Optional[str] = None
    config_instance_id: Optional[str] = None
    direction: Optional[str] = None
    out_business_no: Optional[str] = None
    platform_product_code: Optional[str] = None
    settle_receipt: Optional[GFAOpenAPICommandReceipt] = None
    status: Optional[str] = None
    type: Optional[str] = None
