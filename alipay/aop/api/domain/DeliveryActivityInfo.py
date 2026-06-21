#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryActivityInfo(AlipayModel):
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    activity_type: Optional[str] = None
    bank_card_bin_list: Optional[str] = None
    bank_card_type: Optional[str] = None
    bank_inst_id: Optional[str] = None
    bank_logo: Optional[str] = None
    bank_name: Optional[str] = None
    delivery_card_type: Optional[str] = None
    delivery_prefer_type: Optional[str] = None
    discount_max_amount: Optional[str] = None
    discount_max_ratio: Optional[str] = None
    discount_model: Optional[str] = None
    discount_threshold_amount: Optional[str] = None
    discount_type: Optional[str] = None
    discount_use_scene_list: Optional[str] = None
    gmt_begin: Optional[str] = None
    gmt_end: Optional[str] = None
    voucher_template_id: Optional[str] = None
