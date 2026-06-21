#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LogisticsAccountInfo(AlipayModel):
    audit_desc: Optional[str] = None
    logistics_account_id: Optional[str] = None
    logistics_account_status: Optional[str] = None
    pid: Optional[str] = None
