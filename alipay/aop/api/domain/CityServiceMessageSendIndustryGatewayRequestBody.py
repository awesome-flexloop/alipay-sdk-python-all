#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipayEcoMessageEntity import AlipayEcoMessageEntity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CityServiceMessageSendIndustryGatewayRequestBody(AlipayModel):
    batch_size: Optional[str] = None
    encrypt_type: Optional[str] = None
    msg_list: Optional[List[AlipayEcoMessageEntity]] = None
