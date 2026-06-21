#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CampDetailInfo(AlipayModel):
    begin_time: Optional[str] = None
    biz_id: Optional[str] = None
    biz_type: Optional[str] = None
    camp_desc: Optional[str] = None
    camp_guide: Optional[str] = None
    camp_id: Optional[str] = None
    end_time: Optional[str] = None
    ext_info: Optional[str] = None
    rule_flag_list: Optional[str] = None
    win_limit_daily: Optional[str] = None
    win_limit_life: Optional[str] = None
