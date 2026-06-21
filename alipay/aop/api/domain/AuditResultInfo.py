#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuditResultInfo(AlipayModel):
    audit_reason: Optional[str] = None
    audit_result: Optional[str] = None
    audit_type: Optional[str] = None
