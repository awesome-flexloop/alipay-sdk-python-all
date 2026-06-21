#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ParticipantExtInfo import ParticipantExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransferParticipantInfo(AlipayModel):
    ext_info: Optional[ParticipantExtInfo] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    name: Optional[str] = None
