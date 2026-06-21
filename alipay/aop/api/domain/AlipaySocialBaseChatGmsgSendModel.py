#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseChatGmsgSendModel(AlipayModel):
    biz_memo: Optional[str] = None
    biz_type: Optional[str] = None
    client_msg_id: Optional[str] = None
    delivery_mode: Optional[str] = None
    hidden_side: Optional[str] = None
    link: Optional[str] = None
    push_str: Optional[str] = None
    range_users: Optional[str] = None
    receiver_id: Optional[str] = None
    receiver_usertype: Optional[str] = None
    template_code: Optional[str] = None
    template_data: Optional[str] = None
