#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherRuleInfo(AlipayModel):
    customer_service_tel: Optional[str] = None
    customer_service_url: Optional[str] = None
    usage_rule_text: Optional[str] = None
    usage_rule_url: Optional[str] = None
