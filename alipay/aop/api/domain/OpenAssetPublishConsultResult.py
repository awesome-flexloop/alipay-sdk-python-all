#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenAssetPublishConsultResult(AlipayModel):
    asset_id: Optional[str] = None
    asset_info: Optional[str] = None
    entity_id: Optional[str] = None
    passed: Optional[str] = None
    status: Optional[str] = None
