#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AlipmcMetaqMessageOpenMqBody import AlipmcMetaqMessageOpenMqBody
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipmcMetaqMessageOpenMqDTO(AlipayModel):
    alipmc_message_id: Optional[str] = None
    app_name: Optional[str] = None
    body: Optional[AlipmcMetaqMessageOpenMqBody] = None
    group_id: Optional[str] = None
    message_timestamp: Optional[str] = None
    message_type: Optional[str] = None
