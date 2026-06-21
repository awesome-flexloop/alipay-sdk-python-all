#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CardSubAccountResult import CardSubAccountResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiftCardVo(AlipayModel):
    available_amount: Optional[str] = None
    denomination: Optional[str] = None
    effective_period: Optional[str] = None
    gift_card_instance_no: Optional[str] = None
    gift_card_instance_status: Optional[str] = None
    gift_card_name: Optional[str] = None
    gift_card_no: Optional[str] = None
    gift_card_status: Optional[str] = None
    gmt_create: Optional[str] = None
    merchant_id: Optional[str] = None
    sub_account_info: Optional[CardSubAccountResult] = None
    user_id: Optional[str] = None
    valid_period: Optional[str] = None
