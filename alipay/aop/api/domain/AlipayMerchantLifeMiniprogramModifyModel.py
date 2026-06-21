#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MiniProgramExtraInfo import MiniProgramExtraInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantLifeMiniprogramModifyModel(AlipayModel):
    extra: Optional[MiniProgramExtraInfo] = None
    reason: Optional[str] = None
    request_id: Optional[str] = None
    status: Optional[str] = None
