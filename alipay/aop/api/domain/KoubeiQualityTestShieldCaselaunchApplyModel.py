#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiQualityTestShieldCaselaunchApplyModel(AlipayModel):
    collection_ids: Optional[str] = None
    dingding_token: Optional[str] = None
    ext_infos: Optional[str] = None
