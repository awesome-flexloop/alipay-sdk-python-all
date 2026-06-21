#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ParticipantForm import ParticipantForm
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExtendStrategy(AlipayModel):
    participant_form: Optional[ParticipantForm] = None
    strategy: Optional[str] = None
