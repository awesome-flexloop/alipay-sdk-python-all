#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationMessageHashSendModel(AlipayModel):
    context: Optional[str] = None
    inst_message_id: Optional[str] = None
    open_id: Optional[str] = None
    to_mobile_hash: Optional[str] = None
    trigger_condition: Optional[str] = None
    user_id: Optional[str] = None
