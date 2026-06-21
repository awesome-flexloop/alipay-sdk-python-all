#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IcpAuditInfoList(AlipayModel):
    audit_material: Optional[str] = None
    audit_number: Optional[str] = None
    audit_type: Optional[str] = None
