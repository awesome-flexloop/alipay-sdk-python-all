#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryBotQueryRecommendModel(AlipayModel):
    actual_city_code: Optional[str] = None
    bot_id: Optional[str] = None
    chat_id: Optional[str] = None
    city_code: Optional[str] = None
    identify_id: Optional[str] = None
    open_id: Optional[str] = None
    query: Optional[str] = None
    session_id: Optional[str] = None
    user_id: Optional[str] = None
