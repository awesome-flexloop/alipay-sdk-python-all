#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotSdarttoolMessageSendModel(AlipayModel):
    bi_da: Optional[str] = None
    device_query_type: Optional[str] = None
    immediate_msg: Optional[str] = None
    item_id: Optional[str] = None
    msg_content: Optional[str] = None
    msg_content_type: Optional[str] = None
    msg_expire: Optional[str] = None
    msg_priority: Optional[str] = None
    msg_type: Optional[str] = None
    service_id: Optional[str] = None
    sn: Optional[str] = None
    supplier_id: Optional[str] = None
