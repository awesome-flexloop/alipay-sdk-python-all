#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignCashCreateModel(AlipayModel):
    coupon_name: Optional[str] = None
    end_time: Optional[str] = None
    merchant_link: Optional[str] = None
    prize_msg: Optional[str] = None
    prize_type: Optional[str] = None
    send_freqency: Optional[str] = None
    start_time: Optional[str] = None
    total_money: Optional[str] = None
    total_num: Optional[str] = None
