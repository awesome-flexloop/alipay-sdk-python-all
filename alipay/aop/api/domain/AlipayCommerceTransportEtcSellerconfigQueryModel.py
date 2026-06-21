#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcSellerconfigQueryModel(AlipayModel):
    agent_appid: Optional[str] = None
    agent_pid: Optional[str] = None
    open_id: Optional[str] = None
    query_scopes: Optional[str] = None
    seller_id: Optional[str] = None
    user_id: Optional[str] = None
