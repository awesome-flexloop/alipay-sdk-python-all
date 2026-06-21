#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateYouthServicemessageSendModel(AlipayModel):
    biz_code: Optional[str] = None
    from_app_id: Optional[str] = None
    message_properties: Optional[str] = None
    msg_enum: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    to_user_id: Optional[str] = None
