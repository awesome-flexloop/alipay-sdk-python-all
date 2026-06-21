#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ParticipantExtendParams import ParticipantExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AttendancePariticipantInfoDTO(AlipayModel):
    extend_params: Optional[ParticipantExtendParams] = None
    name: Optional[str] = None
    participant_id: Optional[str] = None
    participant_id_type: Optional[str] = None
