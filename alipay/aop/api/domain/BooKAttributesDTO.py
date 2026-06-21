#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BooKAttributesDTO(AlipayModel):
    ch_info: Optional[str] = None
    chat_id: Optional[str] = None
    mgw_app_name: Optional[str] = None
