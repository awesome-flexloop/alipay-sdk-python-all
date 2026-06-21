#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserPassGrouplistQueryModel(AlipayModel):
    city_code: Optional[str] = None
    group_type: Optional[str] = None
    need_shopinfo: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    partner_id: Optional[str] = None
    time_status: Optional[str] = None
    user_id: Optional[str] = None
