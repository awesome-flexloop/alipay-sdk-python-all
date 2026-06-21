#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCharityCommonwealCreateModel(AlipayModel):
    biz_time: Optional[str] = None
    ext_info: Optional[str] = None
    numerical: Optional[str] = None
    open_id: Optional[str] = None
    original_data: Optional[str] = None
    partner_id: Optional[str] = None
    unique_id: Optional[str] = None
    user_id: Optional[str] = None
