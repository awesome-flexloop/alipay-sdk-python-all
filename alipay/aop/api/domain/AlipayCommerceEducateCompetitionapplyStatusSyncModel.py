#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ParticipantInfo import ParticipantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCompetitionapplyStatusSyncModel(AlipayModel):
    apply_note_info: Optional[str] = None
    apply_status: Optional[str] = None
    extend_info: Optional[str] = None
    from_code: Optional[str] = None
    participant_id: Optional[str] = None
    participant_info: Optional[ParticipantInfo] = None
    source_id: Optional[str] = None
