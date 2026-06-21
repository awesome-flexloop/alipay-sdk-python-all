#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDataCampaignSendModel(AlipayModel):
    camp_category: Optional[str] = None
    camp_channel: Optional[str] = None
    camp_id: Optional[str] = None
    camp_time: Optional[str] = None
    cross_cycle: Optional[str] = None
    cur_num: Optional[str] = None
    ext_info: Optional[str] = None
    notify_type: Optional[str] = None
    serial_no: Optional[str] = None
    total_num: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
