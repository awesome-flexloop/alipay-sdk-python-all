#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignUnitedopencouponReceiveTriggerModel(AlipayModel):
    bind_mobile: Optional[str] = None
    camp_id: Optional[str] = None
    channel_info: Optional[str] = None
    client_ip: Optional[str] = None
    login_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    prize_id: Optional[str] = None
    term_id: Optional[str] = None
    user_id: Optional[str] = None
