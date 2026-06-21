#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProfileRuleInfo(AlipayModel):
    device_type: Optional[str] = None
    id: Optional[str] = None
    item_id: Optional[str] = None
    rule_name: Optional[str] = None
    supplier_id: Optional[str] = None
