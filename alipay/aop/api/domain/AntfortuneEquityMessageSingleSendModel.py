#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MessageTemplate import MessageTemplate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneEquityMessageSingleSendModel(AlipayModel):
    ta_code: Optional[str] = None
    template: Optional[MessageTemplate] = None
    trade_account: Optional[str] = None
