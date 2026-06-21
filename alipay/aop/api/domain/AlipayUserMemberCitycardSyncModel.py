#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserMemberCitycardSyncModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    biz_occur_time: Optional[str] = None
    city_code: Optional[str] = None
    out_card_no: Optional[str] = None
    trade_no: Optional[str] = None
    valid_end: Optional[str] = None
    valid_start: Optional[str] = None
