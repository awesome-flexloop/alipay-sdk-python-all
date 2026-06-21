#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AmpeDeviceInfo import AmpeDeviceInfo
from alipay.aop.api.domain.ChatLocation import ChatLocation
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAmpeChatSendModel(AlipayModel):
    ampe_device_id: Optional[str] = None
    ampe_product_id: Optional[str] = None
    device_info: Optional[AmpeDeviceInfo] = None
    intent_code: Optional[str] = None
    locations: Optional[List[ChatLocation]] = None
    open_id: Optional[str] = None
    query: Optional[str] = None
    req_no: Optional[str] = None
    session_id: Optional[str] = None
    user_id: Optional[str] = None
    user_key: Optional[str] = None
