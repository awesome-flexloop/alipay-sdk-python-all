#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ParticipantPartyBizParams import ParticipantPartyBizParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ParticipantPartyForm(AlipayModel):
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    name: Optional[str] = None
    participant_party_biz_params: Optional[ParticipantPartyBizParams] = None
