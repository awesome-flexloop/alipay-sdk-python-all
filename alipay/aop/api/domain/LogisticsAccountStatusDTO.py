#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LogisticsAccountStatusDTO(AlipayModel):
    audit_desc: Optional[str] = None
    logistics_code: Optional[str] = None
    logistics_name: Optional[str] = None
    status: Optional[str] = None
