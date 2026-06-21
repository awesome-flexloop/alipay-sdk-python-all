#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportFlightsAuthBindModel(AlipayModel):
    auth_code: Optional[str] = None
    auth_scene: Optional[str] = None
    auto_auth: Optional[str] = None
    cancel_all: Optional[str] = None
    channel: Optional[str] = None
    open_id: Optional[str] = None
    operate_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    user_id: Optional[str] = None
