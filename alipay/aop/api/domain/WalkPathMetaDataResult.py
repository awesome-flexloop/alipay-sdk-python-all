#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.WalkPathMetaData import WalkPathMetaData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WalkPathMetaDataResult(AlipayModel):
    paths: Optional[List[WalkPathMetaData]] = None
