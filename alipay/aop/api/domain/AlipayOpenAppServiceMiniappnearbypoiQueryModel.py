#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppServiceMiniappnearbypoiQueryModel(AlipayModel):
    poi_code_list: Optional[str] = None
    service_code: Optional[str] = None
