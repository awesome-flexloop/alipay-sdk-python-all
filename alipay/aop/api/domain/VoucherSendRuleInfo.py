#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherSendRuleInfo(AlipayModel):
    max_quantity_by_day: Optional[str] = None
    natural_person_limit: Optional[str] = None
    phone_number_limit: Optional[str] = None
    phone_number_need_input_limit: Optional[str] = None
    publish_end_time: Optional[str] = None
    publish_start_time: Optional[str] = None
    quantity: Optional[str] = None
    quantity_day_limit_per_user: Optional[str] = None
    quantity_limit_per_user: Optional[str] = None
    quantity_limit_per_user_period_type: Optional[str] = None
    quantity_month_limit_per_user: Optional[str] = None
    quantity_week_limit_per_user: Optional[str] = None
    real_name_limit: Optional[str] = None
