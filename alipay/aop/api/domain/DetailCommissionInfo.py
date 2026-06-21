#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DetailCommissionRoleInfo import DetailCommissionRoleInfo
from alipay.aop.api.domain.LatestCommissionInfo import LatestCommissionInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DetailCommissionInfo(AlipayModel):
    alloc_invalid_time: Optional[str] = None
    alloc_valid_time: Optional[str] = None
    commission_role_list: Optional[List[DetailCommissionRoleInfo]] = None
    commission_status: Optional[str] = None
    isv_rate: Optional[str] = None
    latest_commission: Optional[LatestCommissionInfo] = None
    real_invalid_time: Optional[str] = None
    real_valid_time: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
