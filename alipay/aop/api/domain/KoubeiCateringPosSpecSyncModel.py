#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SpecEntity import SpecEntity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringPosSpecSyncModel(AlipayModel):
    spec: Optional[SpecEntity] = None
    spec_ids: Optional[str] = None
    type: Optional[str] = None
