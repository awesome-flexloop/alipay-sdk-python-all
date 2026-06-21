#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MExtInfo import MExtInfo
from alipay.aop.api.domain.MPromoInfo import MPromoInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MActivityDetailInfo(AlipayModel):
    activity_id: Optional[str] = None
    activity_status: Optional[str] = None
    auto_delay_flag: Optional[str] = None
    biz_scene: Optional[str] = None
    creator: Optional[str] = None
    creator_type: Optional[str] = None
    desc: Optional[str] = None
    display_status: Optional[str] = None
    end_time: Optional[str] = None
    ext_info: Optional[List[MExtInfo]] = None
    name: Optional[str] = None
    out_biz_type: Optional[str] = None
    owner_id: Optional[str] = None
    owner_type: Optional[str] = None
    promo_info_list: Optional[List[MPromoInfo]] = None
    start_time: Optional[str] = None
