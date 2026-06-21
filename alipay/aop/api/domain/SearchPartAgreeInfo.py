#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchPartAgreeInfo(AlipayModel):
    audit_info: Optional[str] = None
    audit_operator: Optional[str] = None
    audit_reason: Optional[str] = None
    audit_type: Optional[str] = None
