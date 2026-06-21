#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScenicAuditInfo import ScenicAuditInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScenicAuditResponse(AlipayModel):
    scenic_audit_info: Optional[List[ScenicAuditInfo]] = None
