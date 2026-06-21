#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcApplyorderSignModel(AlipayModel):
    agent_appid: Optional[str] = None
    agent_pid: Optional[str] = None
    alipay_order_id: Optional[str] = None
    open_id: Optional[str] = None
    out_order_id: Optional[str] = None
    seller_id: Optional[str] = None
    sign_return_url: Optional[str] = None
    user_id: Optional[str] = None
    vehicle_info_sync_flag: Optional[str] = None
