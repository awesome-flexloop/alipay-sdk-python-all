#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OfflineInviteNewerDetailInfo(AlipayModel):
    city_name: Optional[str] = None
    ext_info: Optional[str] = None
    invited_phone: Optional[str] = None
    lbs_rate: Optional[str] = None
    partner_id: Optional[str] = None
    pid: Optional[str] = None
    province_name: Optional[str] = None
    settled: Optional[str] = None
    settled_and_bind: Optional[str] = None
    user_bind_card_time: Optional[str] = None
    user_cert_time: Optional[str] = None
    user_prize_time: Optional[str] = None
