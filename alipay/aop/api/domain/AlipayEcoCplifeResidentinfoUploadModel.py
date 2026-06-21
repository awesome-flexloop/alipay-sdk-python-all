#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CplifeResidentInfo import CplifeResidentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCplifeResidentinfoUploadModel(AlipayModel):
    batch_id: Optional[str] = None
    community_id: Optional[str] = None
    resident_info: Optional[List[CplifeResidentInfo]] = None
