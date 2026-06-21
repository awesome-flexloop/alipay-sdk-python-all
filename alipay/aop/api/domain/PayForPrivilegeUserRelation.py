#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayForPrivilegeUserRelation(AlipayModel):
    join_time: Optional[str] = None
    leave_time: Optional[str] = None
    member_id: Optional[str] = None
    partner_id: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
