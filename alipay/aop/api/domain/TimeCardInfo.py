#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TimeCardInfo(AlipayModel):
    card_id: Optional[str] = None
    desc: Optional[str] = None
    item_id: Optional[str] = None
    logo: Optional[str] = None
    open_id: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
    times: Optional[str] = None
    title: Optional[str] = None
    total_times: Optional[str] = None
    user_id: Optional[str] = None
