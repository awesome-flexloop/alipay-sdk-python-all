#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingBenefitaccountLoanaccountQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    end_time: Optional[str] = None
    last_order_id: Optional[str] = None
    page_size: Optional[str] = None
    principal_user_id: Optional[str] = None
    start_time: Optional[str] = None
