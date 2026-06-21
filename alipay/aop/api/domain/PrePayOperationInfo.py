#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PrePayOperationInfoViewData import PrePayOperationInfoViewData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrePayOperationInfo(AlipayModel):
    scene_code: Optional[str] = None
    view_data: Optional[PrePayOperationInfoViewData] = None
