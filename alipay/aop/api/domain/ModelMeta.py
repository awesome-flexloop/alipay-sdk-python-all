#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ModelMeta(AlipayModel):
    model_desc: Optional[str] = None
    model_name: Optional[str] = None
    model_uk: Optional[str] = None
    query_key: Optional[str] = None
