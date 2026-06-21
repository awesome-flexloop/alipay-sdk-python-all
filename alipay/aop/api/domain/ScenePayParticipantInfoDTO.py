#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ScenePayParticipantBizParamDTO import ScenePayParticipantBizParamDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScenePayParticipantInfoDTO(AlipayModel):
    mcc: Optional[str] = None
    name: Optional[str] = None
    participant_biz_param: Optional[ScenePayParticipantBizParamDTO] = None
    participant_id: Optional[str] = None
    participant_id_type: Optional[str] = None
