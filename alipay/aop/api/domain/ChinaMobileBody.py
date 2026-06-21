#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ChinaMobileVerificationSyncData import ChinaMobileVerificationSyncData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChinaMobileBody(AlipayModel):
    data: Optional[List[ChinaMobileVerificationSyncData]] = None
    reco_id: Optional[str] = None
    rights_id: Optional[str] = None
    verification_cancel_flag: Optional[str] = None
    verification_type: Optional[str] = None
