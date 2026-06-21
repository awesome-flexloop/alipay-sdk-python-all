#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KeyValueMap import KeyValueMap
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrizeCustomDisplayInfo(AlipayModel):
    amount_unit_text: Optional[str] = None
    ceil_money_amount: Optional[str] = None
    discount: Optional[str] = None
    ext_info: Optional[List[KeyValueMap]] = None
    form_type: Optional[str] = None
    item_name: Optional[str] = None
    max_use_count: Optional[str] = None
    original_money_amount: Optional[str] = None
    platform_type: Optional[str] = None
    preferential_money_amount: Optional[str] = None
    prize_background_pic_url: Optional[str] = None
    prize_display_name: Optional[str] = None
    prize_icon: Optional[str] = None
    prize_item_type: Optional[str] = None
    prize_logo: Optional[str] = None
    prize_long_name: Optional[str] = None
    prize_medium_name: Optional[str] = None
    prize_merchant_name: Optional[str] = None
    prize_name_without_amount: Optional[str] = None
    prize_rule_desc: Optional[str] = None
    prize_usage_desc: Optional[str] = None
    promo_link: Optional[str] = None
    scope: Optional[str] = None
    show_amount_text: Optional[str] = None
    specified_money_amount: Optional[str] = None
    sub_form_type: Optional[str] = None
    threshold_amount_text: Optional[str] = None
    threshold_money_amount: Optional[str] = None
