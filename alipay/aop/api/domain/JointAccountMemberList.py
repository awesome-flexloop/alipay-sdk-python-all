#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.JointAccountQuotaDTO import JointAccountQuotaDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JointAccountMemberList(AlipayModel):
    account_quota: Optional[List[JointAccountQuotaDTO]] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
