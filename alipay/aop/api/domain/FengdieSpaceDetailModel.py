#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FengdieSpaceDomains import FengdieSpaceDomains
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FengdieSpaceDetailModel(AlipayModel):
    domains: Optional[List[FengdieSpaceDomains]] = None
    gmt_create: Optional[str] = None
    space_id: Optional[str] = None
    title: Optional[str] = None
