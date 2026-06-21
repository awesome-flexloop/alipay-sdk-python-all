#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MemberCardVoucherBenefitInfo import MemberCardVoucherBenefitInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberCardPrepaidPromotionPlanInfo(AlipayModel):
    benefit: Optional[str] = None
    benefit_voucher_list: Optional[MemberCardVoucherBenefitInfo] = None
    create_time: Optional[str] = None
    end_time: Optional[str] = None
    modify_time: Optional[str] = None
    principal: Optional[str] = None
    promotion_plan_id: Optional[str] = None
    publish_total_num: Optional[str] = None
    publish_total_remain_num: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
