#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityAuditDTO(AlipayModel):
    audit_id: Optional[str] = None
    audit_status: Optional[str] = None
    creator_id: Optional[str] = None
    creator_type: Optional[str] = None
    operation_time: Optional[str] = None
    reason: Optional[str] = None
