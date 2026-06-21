#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechAiCvRsXytileGetModel(AlipayModel):
    biz_name: Optional[str] = None
    crow_type: Optional[str] = None
    date: Optional[str] = None
    index: Optional[str] = None
    object_type: Optional[str] = None
    query_params: Optional[str] = None
    x: Optional[str] = None
    y: Optional[str] = None
    z: Optional[str] = None
