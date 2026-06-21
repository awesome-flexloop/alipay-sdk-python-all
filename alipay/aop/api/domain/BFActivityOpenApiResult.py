#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BFActivityOpenApiInfo import BFActivityOpenApiInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BFActivityOpenApiResult(AlipayModel):
    activity_infos: Optional[List[BFActivityOpenApiInfo]] = None
