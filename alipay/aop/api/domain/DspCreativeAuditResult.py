#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DspCreativeAuditResult(AlipayModel):
    creative_id: Optional[str] = None
    refuse_reason: Optional[str] = None
    status: Optional[str] = None
    template_id: Optional[str] = None
