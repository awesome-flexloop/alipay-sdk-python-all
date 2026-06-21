#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PortraitDataVO import PortraitDataVO
from alipay.aop.api.domain.TgiTagVO import TgiTagVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PortraitsDataTgiVO(AlipayModel):
    portraits: Optional[List[PortraitDataVO]] = None
    top_tgi_tags: Optional[TgiTagVO] = None
