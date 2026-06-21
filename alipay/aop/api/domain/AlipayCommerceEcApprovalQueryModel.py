#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcApprovalQueryModel(AlipayModel):
    approval_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    platform_approval_id: Optional[str] = None
