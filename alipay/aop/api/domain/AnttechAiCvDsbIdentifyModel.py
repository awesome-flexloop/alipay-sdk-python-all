#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DsbImageInfo import DsbImageInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechAiCvDsbIdentifyModel(AlipayModel):
    ant_estimate_no: Optional[str] = None
    estimate_request_no: Optional[str] = None
    image_info: Optional[List[DsbImageInfo]] = None
