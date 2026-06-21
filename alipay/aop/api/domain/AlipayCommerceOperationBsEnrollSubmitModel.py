#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BsEnrollNewParticipant import BsEnrollNewParticipant
from alipay.aop.api.domain.BsEnrollParticipant import BsEnrollParticipant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationBsEnrollSubmitModel(AlipayModel):
    out_activity_id: Optional[str] = None
    participants: Optional[List[BsEnrollParticipant]] = None
    participants_new: Optional[List[BsEnrollNewParticipant]] = None
    plan_id: Optional[str] = None
    solution_code: Optional[str] = None
