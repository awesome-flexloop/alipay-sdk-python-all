#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SimplePermissionRoleDTO(AlipayModel):
    actor_id: Optional[str] = None
    actor_name: Optional[str] = None
    permission_role_code: Optional[str] = None
    permission_role_name: Optional[str] = None
    permission_role_type: Optional[str] = None
