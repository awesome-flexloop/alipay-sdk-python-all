#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskRobotAuditFeedbackReq(AlipayModel):
    audit_result: Optional[str] = None
    audit_status: Optional[str] = None
    request_id: Optional[str] = None
