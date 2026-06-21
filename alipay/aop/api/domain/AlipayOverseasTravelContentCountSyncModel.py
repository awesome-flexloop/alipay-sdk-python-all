#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CountInfo import CountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelContentCountSyncModel(AlipayModel):
    count_infos: Optional[List[CountInfo]] = None
