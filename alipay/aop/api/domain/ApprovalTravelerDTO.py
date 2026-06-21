#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApprovalTravelerDTO(AlipayModel):
    employee_id: Optional[str] = None
    external_user_mobile: Optional[str] = None
    external_user_name: Optional[str] = None
