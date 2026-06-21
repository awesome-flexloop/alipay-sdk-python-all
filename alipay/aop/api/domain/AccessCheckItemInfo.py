#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccessCheckItemInfo(AlipayModel):
    access_check: Optional[str] = None
    rule_id: Optional[str] = None
    rule_name: Optional[str] = None
    tips: Optional[str] = None
