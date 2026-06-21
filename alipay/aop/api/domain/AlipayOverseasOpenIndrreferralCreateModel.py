#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IndrReferralCodeRequestParamDTO import IndrReferralCodeRequestParamDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasOpenIndrreferralCreateModel(AlipayModel):
    referral_params: Optional[IndrReferralCodeRequestParamDTO] = None
    scene_type: Optional[str] = None
