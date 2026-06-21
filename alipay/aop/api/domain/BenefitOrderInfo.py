#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BenefitRewardInfo import BenefitRewardInfo
from alipay.aop.api.domain.BenefitRightOrderInfo import BenefitRightOrderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitOrderInfo(AlipayModel):
    end_time: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    reward_info: Optional[BenefitRewardInfo] = None
    right_order_info_list: Optional[List[BenefitRightOrderInfo]] = None
    scene_code: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    sub_scene_code: Optional[str] = None
    template_code: Optional[str] = None
    user_id: Optional[str] = None
