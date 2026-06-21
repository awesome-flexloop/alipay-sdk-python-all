#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AdGroup import AdGroup
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdPlan(AlipayModel):
    ad_user_id: Optional[str] = None
    budget: Optional[str] = None
    end_date: Optional[str] = None
    group_list: Optional[AdGroup] = None
    plan_id: Optional[str] = None
    plan_name: Optional[str] = None
    quantity: Optional[str] = None
    start_date: Optional[str] = None
