#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniappBrandAuditResult(AlipayModel):
    brand_id: Optional[str] = None
    brand_name: Optional[str] = None
    brand_status: Optional[str] = None
    has_brand: Optional[str] = None
    invalid_reason: Optional[str] = None
    reject_reason: Optional[str] = None
