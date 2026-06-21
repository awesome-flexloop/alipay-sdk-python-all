#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BehaviorQueryRequest import BehaviorQueryRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantQipanBehaviorQueryModel(AlipayModel):
    request_params: Optional[BehaviorQueryRequest] = None
    scene_code: Optional[str] = None
