#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoTextVoiceTransferModel(AlipayModel):
    called_number: Optional[str] = None
    out_id: Optional[str] = None
    tts_code: Optional[str] = None
    tts_param: Optional[str] = None
