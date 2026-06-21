#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ParticipantInfo import ParticipantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateInfoParticipantCertifyModel(AlipayModel):
    apply_note_info: Optional[str] = None
    extend_info: Optional[str] = None
    from_code: Optional[str] = None
    participant_info: Optional[List[ParticipantInfo]] = None
    source_id: Optional[str] = None
