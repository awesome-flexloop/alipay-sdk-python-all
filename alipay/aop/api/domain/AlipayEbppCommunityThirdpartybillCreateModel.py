#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityThirdpartybillCreateModel(AlipayModel):
    alipay_uid: Optional[str] = None
    amount: Optional[str] = None
    bill_detail_url: Optional[str] = None
    bill_end_time: Optional[str] = None
    bill_start_time: Optional[str] = None
    biz_no: Optional[str] = None
    community_room_id: Optional[str] = None
    open_id: Optional[str] = None
    out_community_id: Optional[str] = None
