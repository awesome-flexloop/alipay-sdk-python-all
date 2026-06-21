#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationShangouStoreandgoodsRecommendModel(AlipayModel):
    agent_id: Optional[str] = None
    channel: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    open_id: Optional[str] = None
    query: Optional[str] = None
    session_id: Optional[str] = None
    user_id: Optional[str] = None
