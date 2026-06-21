#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DanmuGameUserInfo import DanmuGameUserInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DanmuGameData(AlipayModel):
    content: Optional[str] = None
    content_list: Optional[str] = None
    count: Optional[str] = None
    gift_count: Optional[str] = None
    gift_id: Optional[str] = None
    gift_name: Optional[str] = None
    gift_total_price: Optional[str] = None
    gift_unit_price: Optional[str] = None
    head_url: Optional[str] = None
    open_id: Optional[str] = None
    unique_no: Optional[str] = None
    user_info: Optional[DanmuGameUserInfo] = None
    user_name: Optional[str] = None
