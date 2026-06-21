#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommissionFirstRoleInfo import CommissionFirstRoleInfo
from alipay.aop.api.domain.ItemModeCommissionInfo import ItemModeCommissionInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IsvCommissionInfo(AlipayModel):
    commission_first_role_list: Optional[List[CommissionFirstRoleInfo]] = None
    commission_invalid_time: Optional[str] = None
    commission_mode: Optional[str] = None
    commission_scene: Optional[str] = None
    commission_valid_time: Optional[str] = None
    isv_rate: Optional[str] = None
    item_mode_commission_list: Optional[List[ItemModeCommissionInfo]] = None
    long_term: Optional[str] = None
    merchant_app_id: Optional[str] = None
