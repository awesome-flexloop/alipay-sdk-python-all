#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PBCHitDetail import PBCHitDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PBCScanResult(AlipayModel):
    hit_details: Optional[List[PBCHitDetail]] = None
