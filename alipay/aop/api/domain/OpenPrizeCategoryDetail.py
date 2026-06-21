#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenPrizeCategoryDetail(AlipayModel):
    available_receive: Optional[str] = None
    category_available_receive: Optional[str] = None
    current_group_receive: Optional[str] = None
    current_receive: Optional[str] = None
    from_amount: Optional[str] = None
    group_available_receive: Optional[str] = None
    group_limit: Optional[str] = None
    group_real_available_receive: Optional[str] = None
    group_view_order: Optional[str] = None
    inner_view_order: Optional[str] = None
    prize_id: Optional[str] = None
    reach_category_limit: Optional[str] = None
    reach_group_limit: Optional[str] = None
    reach_upper_limit: Optional[str] = None
    receive_limit: Optional[str] = None
    remain_budget: Optional[str] = None
    status: Optional[str] = None
    template_id: Optional[str] = None
    to_amount: Optional[str] = None
    voucher_biz_code: Optional[str] = None
