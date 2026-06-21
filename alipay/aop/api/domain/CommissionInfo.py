#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommissionRoleInfo import CommissionRoleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommissionInfo(AlipayModel):
    commission_role_list: Optional[List[CommissionRoleInfo]] = None
    isv_rate: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
