#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicPartnerSubscribeSyncModel(AlipayModel):
    accept_msg: Optional[str] = None
    follow_object_id: Optional[str] = None
    operate_type: Optional[str] = None
    push_switch: Optional[str] = None
    source_id: Optional[str] = None
    user_id: Optional[str] = None
