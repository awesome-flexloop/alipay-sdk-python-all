#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApprovalParticipant(AlipayModel):
    employee_id: Optional[str] = None
    external_user: Optional[str] = None
    mobile: Optional[str] = None
    participant_name: Optional[str] = None
