#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivityAuditDTO import ActivityAuditDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityOrderDTO(AlipayModel):
    activity_audit_list: Optional[List[ActivityAuditDTO]] = None
    audit_status: Optional[str] = None
    order_id: Optional[str] = None
    order_status: Optional[str] = None
    order_type: Optional[str] = None
