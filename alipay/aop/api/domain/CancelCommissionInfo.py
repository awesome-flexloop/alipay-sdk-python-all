#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CancelCommissionRoleInfo import CancelCommissionRoleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CancelCommissionInfo(AlipayModel):
    commission_role_list: Optional[List[CancelCommissionRoleInfo]] = None
    modify_isv_rule: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
