#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDataResultSendModel(AlipayModel):
    channel: Optional[str] = None
    interface_version: Optional[str] = None
    op_code: Optional[str] = None
    result_code: Optional[str] = None
    scene_code: Optional[str] = None
    scene_data: Optional[str] = None
    target_id: Optional[str] = None
    target_id_type: Optional[str] = None
