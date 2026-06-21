#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceSgxGatewayQueryModel(AlipayModel):
    biz_handler: Optional[str] = None
    biz_handler_input: Optional[str] = None
    institution_uuid: Optional[str] = None
    request_uuid: Optional[str] = None
