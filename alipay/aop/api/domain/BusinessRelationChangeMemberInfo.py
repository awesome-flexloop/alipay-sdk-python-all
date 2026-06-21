#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessRelationChangeMemberInfo(AlipayModel):
    change_code: Optional[str] = None
    ip_role_desc: Optional[str] = None
    ip_role_id: Optional[str] = None
    ip_role_type: Optional[str] = None
