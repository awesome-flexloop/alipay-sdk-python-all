#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivityRuleDetail import ActivityRuleDetail
from alipay.aop.api.domain.ActivityShop import ActivityShop
from alipay.aop.api.domain.ActivityStat import ActivityStat
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Activity(AlipayModel):
    activity_name: Optional[str] = None
    activity_no: Optional[str] = None
    activity_rule_detail: Optional[ActivityRuleDetail] = None
    activity_shop_list: Optional[List[ActivityShop]] = None
    activity_stat: Optional[ActivityStat] = None
    activity_status: Optional[str] = None
    brand_name: Optional[str] = None
    end_time: Optional[str] = None
    fulfil_dimension: Optional[str] = None
    invoke_app_id: Optional[str] = None
    out_activity_no: Optional[str] = None
    partner_id: Optional[str] = None
    rule_type: Optional[str] = None
    rule_type_desc: Optional[str] = None
    start_time: Optional[str] = None
