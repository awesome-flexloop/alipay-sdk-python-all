#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrgNodeDTO import OrgNodeDTO
from alipay.aop.api.domain.UserDTO import UserDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrgRoleDTO(AlipayModel):
    node: Optional[OrgNodeDTO] = None
    role: Optional[str] = None
    user_list: Optional[List[UserDTO]] = None
