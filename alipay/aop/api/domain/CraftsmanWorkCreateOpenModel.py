#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CraftsmanWorkCreateOpenModel(AlipayModel):
    duration: Optional[str] = None
    media_id: Optional[str] = None
    media_type: Optional[str] = None
    out_work_id: Optional[str] = None
    title: Optional[str] = None
