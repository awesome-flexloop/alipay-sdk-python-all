#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BsParticipantDTO import BsParticipantDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationBsEnrollsRecoverModel(AlipayModel):
    participants: Optional[List[BsParticipantDTO]] = None
    plan_id: Optional[str] = None
