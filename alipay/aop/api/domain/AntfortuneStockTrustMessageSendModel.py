#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Kv import Kv
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockTrustMessageSendModel(AlipayModel):
    message_id: Optional[str] = None
    message_params: Optional[Kv] = None
    message_type: Optional[str] = None
    trust_user_id: Optional[str] = None
