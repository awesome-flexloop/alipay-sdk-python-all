#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ParticipantBizParam import ParticipantBizParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthParticipantInfo(AlipayModel):
    name: Optional[str] = None
    participant_biz_param: Optional[ParticipantBizParam] = None
    participant_id: Optional[str] = None
    participant_id_type: Optional[str] = None
