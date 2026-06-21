#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiftCardTemplate(AlipayModel):
    business_params: Optional[str] = None
    denomination: Optional[str] = None
    effective_end_date: Optional[str] = None
    effective_period: Optional[str] = None
    effective_start_date: Optional[str] = None
    end_date: Optional[str] = None
    gift_card_template_name: Optional[str] = None
    price: Optional[str] = None
    settle_account_no: Optional[str] = None
    start_date: Optional[str] = None
    stock_num: Optional[str] = None
    valid_date: Optional[str] = None
    valid_period: Optional[str] = None
    valid_type: Optional[str] = None
