#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UserSubOrgAndRoleDTO import UserSubOrgAndRoleDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserOrgAndRoleDTO(AlipayModel):
    id: Optional[str] = None
    org_id: Optional[str] = None
    org_name: Optional[str] = None
    passport_id: Optional[str] = None
    role_type: Optional[str] = None
    user_sub_org_and_role_list: Optional[List[UserSubOrgAndRoleDTO]] = None
