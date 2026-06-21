#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMallCircleRecommenditemQueryModel(AlipayModel):
    city_code: Optional[str] = None
    data_set_id: Optional[str] = None
    display_channel: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    page_size: Optional[str] = None
    start: Optional[str] = None
    terminal_type: Optional[str] = None
    tribe_id: Optional[str] = None
    user_id: Optional[str] = None
