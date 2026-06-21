#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SpiVoiceCallback import SpiVoiceCallback
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoTextVoiceNotifyModel(AlipayModel):
    callbacks: Optional[List[SpiVoiceCallback]] = None
