#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotvspOrguserDeleteModel(AlipayModel):
    entity_id: Optional[str] = None
    entity_type: Optional[str] = None
    face_id: Optional[str] = None
    group_id: Optional[str] = None
    isv_app_id: Optional[str] = None
    isv_name: Optional[str] = None
    isv_pid: Optional[str] = None
