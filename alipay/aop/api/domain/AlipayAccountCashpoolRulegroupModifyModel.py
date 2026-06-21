#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InstAllocationQuotaVO import InstAllocationQuotaVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountCashpoolRulegroupModifyModel(AlipayModel):
    cash_pool_id: Optional[str] = None
    config_type: Optional[str] = None
    inst_allocation_quota_vo_list: Optional[List[InstAllocationQuotaVO]] = None
    operator: Optional[str] = None
    parent_target_water_line: Optional[str] = None
    rule_group_id: Optional[str] = None
    rule_group_status: Optional[str] = None
    trigger_time: Optional[str] = None
    water_mode: Optional[str] = None
