#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemPlanContentDO import ItemPlanContentDO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantLiveItemplanModifyModel(AlipayModel):
    content: Optional[List[ItemPlanContentDO]] = None
    end_time: Optional[str] = None
    op_type: Optional[str] = None
    operator_appid: Optional[str] = None
    operator_type: Optional[str] = None
    plan_name: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    target_id: Optional[str] = None
    target_range: Optional[str] = None
    target_type: Optional[str] = None
