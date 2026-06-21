#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JointAccountQuotaDTO import JointAccountQuotaDTO
from alipay.aop.api.domain.MemberExtInfo import MemberExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JointAccountMemberDTO(AlipayModel):
    account_quota: Optional[JointAccountQuotaDTO] = None
    member_ext_info: Optional[MemberExtInfo] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
