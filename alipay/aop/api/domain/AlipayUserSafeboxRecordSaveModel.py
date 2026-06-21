#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserSafeboxRecordSaveModel(AlipayModel):
    content: Optional[str] = None
    key_version: Optional[str] = None
    open_id: Optional[str] = None
    scene_code: Optional[str] = None
    title: Optional[str] = None
    unique_id: Optional[str] = None
    user_id: Optional[str] = None
