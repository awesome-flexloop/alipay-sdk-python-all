#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DefiCustMemberDTO import DefiCustMemberDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DefiCustUserDTO(AlipayModel):
    admin_name: Optional[str] = None
    member_info: Optional[DefiCustMemberDTO] = None
    role_types: Optional[str] = None
    status: Optional[str] = None
    user_email: Optional[str] = None
    user_id: Optional[str] = None
    user_mobile: Optional[str] = None
    user_name: Optional[str] = None
