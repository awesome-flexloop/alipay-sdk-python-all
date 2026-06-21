#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MessageContext import MessageContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MessageTemplate(AlipayModel):
    context: Optional[MessageContext] = None
    template_id: Optional[str] = None
