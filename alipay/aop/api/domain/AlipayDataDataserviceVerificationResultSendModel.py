#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DxVerifyResultItem import DxVerifyResultItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceVerificationResultSendModel(AlipayModel):
    record_id: Optional[str] = None
    result_items: Optional[List[DxVerifyResultItem]] = None
