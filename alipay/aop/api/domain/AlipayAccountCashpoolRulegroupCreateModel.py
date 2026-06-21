#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InstAllocationQuotaVO import InstAllocationQuotaVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountCashpoolRulegroupCreateModel(AlipayModel):
    cash_pool_id: Optional[str] = None
    effective_time: Optional[str] = None
    expire_time: Optional[str] = None
    inst_allocation_quota_vo_list: Optional[List[InstAllocationQuotaVO]] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    out_biz_no: Optional[str] = None
    parent_target_water_line: Optional[str] = None
    rule_group_name: Optional[str] = None
    rule_group_type: Optional[str] = None
    trigger_time: Optional[str] = None
    water_mode: Optional[str] = None
