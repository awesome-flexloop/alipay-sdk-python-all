#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserInfoDetail(AlipayModel):
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    out_member_id: Optional[str] = None
    user_info_id: Optional[str] = None
    user_info_type: Optional[str] = None
    user_name: Optional[str] = None
