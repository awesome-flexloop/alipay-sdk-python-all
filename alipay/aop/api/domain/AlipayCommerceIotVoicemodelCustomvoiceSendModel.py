#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CustomVoiceVO import CustomVoiceVO
from alipay.aop.api.domain.ServiceModelContext import ServiceModelContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotVoicemodelCustomvoiceSendModel(AlipayModel):
    context: Optional[ServiceModelContext] = None
    custom_voice: Optional[CustomVoiceVO] = None
