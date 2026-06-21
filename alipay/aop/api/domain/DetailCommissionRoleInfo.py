#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LatestCommissionInfo import LatestCommissionInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DetailCommissionRoleInfo(AlipayModel):
    latest_commission: Optional[LatestCommissionInfo] = None
    role_account_name: Optional[str] = None
    role_alipay_account: Optional[str] = None
    role_confirm_url: Optional[str] = None
    role_level: Optional[str] = None
    role_rate: Optional[str] = None
    role_status: Optional[str] = None
    role_type: Optional[str] = None
