#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseChatSendModel(AlipayModel):
    biz_memo: Optional[str] = None
    client_msg_id: Optional[str] = None
    link: Optional[str] = None
    receiver_id: Optional[str] = None
    receiver_usertype: Optional[str] = None
    template_data: Optional[str] = None
    template_type: Optional[str] = None
