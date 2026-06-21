#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CraftsmanWorkOpenModel(AlipayModel):
    craftsman_id: Optional[str] = None
    duration: Optional[str] = None
    media_id: Optional[str] = None
    media_type: Optional[str] = None
    status: Optional[str] = None
    title: Optional[str] = None
    work_id: Optional[str] = None
