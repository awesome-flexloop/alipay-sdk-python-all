#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityBudgetInfo import ActivityBudgetInfo
from alipay.aop.api.domain.ActivityCrowdInfo import ActivityCrowdInfo
from alipay.aop.api.domain.ActivityPromotionInfo import ActivityPromotionInfo
from alipay.aop.api.domain.ActivityUserUsageLimitInfo import ActivityUserUsageLimitInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityDiscountInfo(AlipayModel):
    activity_budget_info: Optional[ActivityBudgetInfo] = None
    activity_crowd_info: Optional[ActivityCrowdInfo] = None
    activity_description: Optional[str] = None
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    activity_promotion_info: Optional[ActivityPromotionInfo] = None
    activity_user_usage_limit_info: Optional[ActivityUserUsageLimitInfo] = None
    end_date: Optional[str] = None
    out_biz_no: Optional[str] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
