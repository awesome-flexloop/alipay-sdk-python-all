#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherQuerySendRuleInfo(AlipayModel):
    natural_person_limit: Optional[str] = None
    phone_number_limit: Optional[str] = None
    publish_end_time: Optional[str] = None
    publish_start_time: Optional[str] = None
    quantity: Optional[str] = None
    quantity_limit_per_user: Optional[str] = None
    quantity_limit_per_user_period_type: Optional[str] = None
    real_name_limit: Optional[str] = None
    user_id_limit: Optional[str] = None
    voucher_available_scene: Optional[str] = None
