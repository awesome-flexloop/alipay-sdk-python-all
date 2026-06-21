#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ContentAuditResult import ContentAuditResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RcSmartAuditResponse(AlipayModel):
    data: Optional[ContentAuditResult] = None
    message: Optional[str] = None
    result_code: Optional[str] = None
    success: Optional[str] = None
