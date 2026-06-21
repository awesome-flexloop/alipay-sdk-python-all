#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDataSendModel(AlipayModel):
    channel: Optional[str] = None
    op_code: Optional[str] = None
    op_data: Optional[str] = None
    open_id: Optional[str] = None
    scene_code: Optional[str] = None
    scene_data: Optional[str] = None
    target_id: Optional[str] = None
    target_id_type: Optional[str] = None
    version: Optional[str] = None
